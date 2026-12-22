#!/usr/bin/env python3
"""Structural validator for the ai-first-skills marketplace.

Checks:
- marketplace.json: required fields, every listed plugin dir exists
- each .claude-plugin/plugin.json: required fields, version matches marketplace version
- each root plugin.json (portable Agent Plugins manifest, agent-plugins.org):
  conforms to the 1.0.0 closed schema and stays in sync with .claude-plugin/plugin.json
- all JSON manifests: no duplicate keys
- skills: SKILL.md exists, frontmatter has name + description, name matches directory
- knowledge skills (model-invoked): description has "Use when…" trigger phrases, no $ARGUMENTS
- workflow skills (disable-model-invocation: true): frontmatter has argument-hint, body contains $ARGUMENTS
- no legacy commands/ directory (commands were migrated to workflow skills)
- the skills shared by both plugins (exposure-plans, product-layout, migrate-layout) are byte-identical in afpm and afpb (sync rule)
- plain writing: every SKILL.md carries the canonical "Plain writing" note, and no skill file uses the listed figurative wording (lives in, hangs from, kill…)
- product root: every skill file that names docs/product/ carries the canonical "Product root" note, and no skill file names a v1 path (a bare product/…) outside that note
- plugin README exists
- CHANGELOG.md: newest "## vX.Y.Z — YYYY-MM-DD" heading matches the marketplace version
- release tag (when RELEASE_TAG or a GitHub tag ref is set): equals "v" + marketplace version

Exit code 0 = all good, 1 = errors found.
"""

import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent
errors: list[str] = []
warnings: list[str] = []

# Closed schema of https://agent-plugins.org/schemas/1.0.0/plugin.schema.json
PORTABLE_SCHEMA_URL = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
PORTABLE_ALLOWED_KEYS = {
    "$schema", "name", "version", "description", "author",
    "homepage", "repository", "license", "keywords", "extensions",
}
PORTABLE_AUTHOR_KEYS = {"name", "email", "url"}
PORTABLE_NAME_RE = re.compile(r"^(?!.*(?:--|\.\.))[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?$")

# Skills that exist in BOTH plugins by design and must stay byte-identical.
SHARED_SKILLS = ("exposure-plans", "product-layout", "migrate-layout")

# Skills that define the layout: they may name v1 paths and need no Product root note.
LAYOUT_SKILLS = ("product-layout", "migrate-layout")

# The canonical note every skill that names docs/product/ must carry verbatim.
PRODUCT_ROOT_NOTE = (
    "**Product root.** `docs/product/` is the default location, not a fixed path. "
    "Before reading or writing, resolve the real root: a location declared in the repo's "
    "`CLAUDE.md` or `AGENTS.md` takes precedence, then an existing `docs/product/`, then an existing "
    "`product/` at the repo root; with none, create `docs/product/` on first write. "
    "Read every `docs/product/…` path in this skill against that root. If the root is still "
    "in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated "
    "files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` "
    "before writing anything. After saving "
    "a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the "
    "`product-layout` skill."
)
V1_PATH_RE = re.compile(r"(?<![\w/-])product/")

# The canonical note every skill carries verbatim: deliverables in plain, literal words.
PLAIN_WRITING_NOTE = (
    "**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for "
    "what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is "
    "confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, "
    "and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what "
    "it means instead of translating it word by word. State each claim directly: do not build a sentence on "
    "a contrast (\"it is not X, it is Y\") and do not close a section with a memorable phrase. Use one name "
    "for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of "
    "joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, "
    "`assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a "
    "fact the evidence does not give. "
    "When the output is in Spanish, write neutral Spanish and address the reader as \"tú\" (\"confirma\", \"divide\"): never \"usted\" (\"confirme\") and never voseo (\"confirmá\", \"dividí\"), also when the user writes with voseo. "
    "In Spanish, an \"assumption\" is a \"supuesto\", never a \"creencia\" or an \"asunción\"; the `assumption` label stays in English like every fixed token. "
    "Quotes and verbatims stay as they were said, and a persona or a "
    "stakeholder speaking in character speaks as that person would."
)
# Figurative wording that must not come back into skill text: the model copies the register
# of a skill into the deliverable, and these read as metaphors once translated.
FIGURATIVE_RE = re.compile(
    r"\b(lives? in|lives? (?:there|here|inside|outside|apart)|living (?:file|artifact)|hangs? from|hung from"
    r"|kills?|killed|spawns?|product memory|in disguise|evidence-grounded)\b",
    re.IGNORECASE,
)


def load_json(path: Path) -> dict:
    """json.loads that flags duplicate keys instead of silently keeping the last one."""
    def hook(pairs):
        obj = {}
        for key, value in pairs:
            if key in obj:
                errors.append(f"{path.relative_to(ROOT)}: duplicate key '{key}'")
            obj[key] = value
        return obj

    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=hook)


def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"\A---\n(.*?)\n---\n", text, re.DOTALL)
    if not m:
        return {}
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            key, _, value = line.partition(":")
            fm[key.strip()] = value.strip().strip('"')
    return fm


def check_marketplace() -> dict:
    path = ROOT / ".claude-plugin" / "marketplace.json"
    if not path.exists():
        errors.append("missing .claude-plugin/marketplace.json")
        return {}
    data = load_json(path)
    for field in ("name", "version", "description", "owner", "plugins"):
        if field not in data:
            errors.append(f"marketplace.json: missing field '{field}'")
    return data


def check_plugin(plugin_dir: Path, marketplace_version: str) -> None:
    manifest = plugin_dir / ".claude-plugin" / "plugin.json"
    if not manifest.exists():
        errors.append(f"{plugin_dir.name}: missing .claude-plugin/plugin.json")
        return
    data = load_json(manifest)
    for field in ("name", "version", "description"):
        if field not in data:
            errors.append(f"{plugin_dir.name}/plugin.json: missing field '{field}'")
    if data.get("name") != plugin_dir.name:
        errors.append(f"{plugin_dir.name}/plugin.json: name '{data.get('name')}' != directory name")
    if data.get("version") != marketplace_version:
        errors.append(
            f"{plugin_dir.name}/plugin.json: version {data.get('version')} != marketplace {marketplace_version}"
        )
    if not (plugin_dir / "README.md").exists():
        errors.append(f"{plugin_dir.name}: missing README.md")

    check_portable_manifest(plugin_dir, data)

    skills_dir = plugin_dir / "skills"
    if skills_dir.is_dir():
        for skill_dir in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
            skill_md = skill_dir / "SKILL.md"
            if not skill_md.exists():
                errors.append(f"{skill_dir.relative_to(ROOT)}: missing SKILL.md")
                continue
            fm = frontmatter(skill_md)
            if not fm.get("name"):
                errors.append(f"{skill_md.relative_to(ROOT)}: frontmatter missing 'name'")
            elif fm["name"] != skill_dir.name:
                errors.append(
                    f"{skill_md.relative_to(ROOT)}: name '{fm['name']}' != directory '{skill_dir.name}'"
                )
            if not fm.get("description"):
                errors.append(f"{skill_md.relative_to(ROOT)}: frontmatter missing 'description'")

            body = skill_md.read_text(encoding="utf-8")
            if fm.get("disable-model-invocation") == "true":
                # workflow skill (user-invoked, verb)
                if not fm.get("argument-hint"):
                    errors.append(f"{skill_md.relative_to(ROOT)}: workflow skill missing 'argument-hint'")
                if "$ARGUMENTS" not in body:
                    warnings.append(f"{skill_md.relative_to(ROOT)}: workflow skill body does not use $ARGUMENTS")
            else:
                # knowledge skill (model-invoked, noun)
                if fm.get("description") and "use when" not in fm["description"].lower():
                    warnings.append(
                        f"{skill_md.relative_to(ROOT)}: description has no 'Use when…' trigger phrases"
                    )
                if "$ARGUMENTS" in body:
                    errors.append(
                        f"{skill_md.relative_to(ROOT)}: knowledge skill uses $ARGUMENTS "
                        "(add 'disable-model-invocation: true' if this is a workflow skill)"
                    )

    if (plugin_dir / "commands").is_dir():
        errors.append(
            f"{plugin_dir.name}: legacy commands/ directory found — commands were migrated to "
            "workflow skills (skills/{name}/SKILL.md with 'disable-model-invocation: true')"
        )


def check_portable_manifest(plugin_dir: Path, claude_data: dict) -> None:
    """Validate the root plugin.json (portable Agent Plugins 1.0.0 manifest)
    and keep it in sync with .claude-plugin/plugin.json."""
    path = plugin_dir / "plugin.json"
    rel = f"{plugin_dir.name}/plugin.json (portable)"
    if not path.exists():
        errors.append(f"{plugin_dir.name}: missing root plugin.json (portable Agent Plugins manifest)")
        return
    data = load_json(path)

    if data.get("$schema") != PORTABLE_SCHEMA_URL:
        errors.append(f"{rel}: $schema must be '{PORTABLE_SCHEMA_URL}'")
    for key in data:
        if key not in PORTABLE_ALLOWED_KEYS:
            errors.append(f"{rel}: field '{key}' not allowed by the closed schema")
    name = data.get("name", "")
    if not name:
        errors.append(f"{rel}: missing field 'name'")
    elif not (1 <= len(name) <= 64 and PORTABLE_NAME_RE.match(name)):
        errors.append(f"{rel}: name '{name}' violates the schema name pattern")
    author = data.get("author")
    if isinstance(author, dict):
        for key in author:
            if key not in PORTABLE_AUTHOR_KEYS:
                errors.append(f"{rel}: author field '{key}' not allowed by the closed schema")

    # sync rule: shared fields must match the Claude Code manifest
    for field in ("name", "version", "description", "author", "homepage", "license", "keywords"):
        if data.get(field) != claude_data.get(field):
            errors.append(
                f"{rel}: field '{field}' differs from .claude-plugin/plugin.json"
            )


def check_shared_skills_sync() -> None:
    for name in SHARED_SKILLS:
        a = ROOT / "afpm" / "skills" / name / "SKILL.md"
        b = ROOT / "afpb" / "skills" / name / "SKILL.md"
        if not (a.exists() and b.exists()):
            errors.append(f"{name}: shared skill must exist in both afpm and afpb (sync rule in CLAUDE.md)")
        elif a.read_bytes() != b.read_bytes():
            errors.append(f"{name} SKILL.md differs between afpm and afpb (sync rule in CLAUDE.md)")


def check_product_root(plugin_dir: Path) -> None:
    """Skills address the product root one way: docs/product/ plus the canonical note."""
    skills_dir = plugin_dir / "skills"
    if not skills_dir.is_dir():
        return
    for path in sorted(skills_dir.rglob("*.md")):
        if path.parent.name in LAYOUT_SKILLS:
            continue
        rel = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")
        if "docs/product/" in text and PRODUCT_ROOT_NOTE not in text:
            errors.append(f"{rel}: names docs/product/ without the canonical Product root note")
        if V1_PATH_RE.search(text.replace(PRODUCT_ROOT_NOTE, "")):
            errors.append(f"{rel}: names a v1 path (product/… without docs/) — use the v2 layout")


def check_plain_writing(plugin_dir: Path) -> None:
    """Every skill carries the Plain writing note, and no skill file uses the listed figurative wording."""
    skills_dir = plugin_dir / "skills"
    if not skills_dir.is_dir():
        return
    for path in sorted(skills_dir.rglob("*.md")):
        rel = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")
        if path.name == "SKILL.md" and PLAIN_WRITING_NOTE not in text:
            errors.append(f"{rel}: missing the canonical Plain writing note")
        for n, line in enumerate(text.splitlines(), 1):
            m = FIGURATIVE_RE.search(line)
            if m:
                errors.append(f"{rel}:{n}: figurative wording '{m.group(0)}' — use the literal verb")


def check_changelog(version: str) -> None:
    """CHANGELOG.md is the source of truth: its newest heading must name the manifest version."""
    path = ROOT / "CHANGELOG.md"
    if not path.exists():
        errors.append("missing CHANGELOG.md")
        return
    m = re.search(r"^## v(\S+) — \d{4}-\d{2}-\d{2}\s*$", path.read_text(encoding="utf-8"), re.MULTILINE)
    if not m:
        errors.append("CHANGELOG.md: no '## vX.Y.Z — YYYY-MM-DD' heading found")
    elif m.group(1) != version:
        errors.append(f"CHANGELOG.md: newest heading is v{m.group(1)}, manifests say {version}")


def release_tag() -> str:
    """The tag being released, if any: RELEASE_TAG, or the GitHub Actions tag ref."""
    if os.environ.get("RELEASE_TAG"):
        return os.environ["RELEASE_TAG"]
    if os.environ.get("GITHUB_REF_TYPE") == "tag":
        return os.environ.get("GITHUB_REF_NAME", "")
    return ""


def check_release_tag(version: str) -> None:
    """When running against a release tag, the tag must equal 'v' + manifest version."""
    tag = release_tag()
    if not tag:
        return
    if tag != f"v{version}":
        errors.append(f"release tag '{tag}' != 'v{version}' (bump the manifests or retag)")


def main() -> int:
    marketplace = check_marketplace()
    version = marketplace.get("version", "")
    for entry in marketplace.get("plugins", []):
        plugin_dir = ROOT / entry.get("source", "").lstrip("./")
        if not plugin_dir.is_dir():
            errors.append(f"marketplace.json: plugin source '{entry.get('source')}' not found")
            continue
        check_plugin(plugin_dir, version)
        check_product_root(plugin_dir)
        check_plain_writing(plugin_dir)
    check_shared_skills_sync()
    check_changelog(version)
    check_release_tag(version)

    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")
    print(f"\n{len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
