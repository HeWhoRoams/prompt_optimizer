"""Render portable prompt-optimizer artifacts from the canonical Agent Skill."""

from __future__ import annotations

import argparse
import io
import json
import re
import sys
import tempfile
import zipfile
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / ".agents" / "skills" / "prompt-optimizer"
CANONICAL = SKILL_DIR / "SKILL.md"
STANDALONE = ROOT / "prompt_optimizer.md"
PLUGIN_DIR = ROOT / "plugins" / "prompt-optimizer"
MARKETPLACE = ROOT / ".agents" / "plugins" / "marketplace.json"
GENERATED_SKILL_PATHS = (
    ROOT / ".claude" / "skills" / "prompt-optimizer" / "SKILL.md",
    ROOT / ".github" / "skills" / "prompt-optimizer" / "SKILL.md",
    PLUGIN_DIR / "skills" / "prompt-optimizer" / "SKILL.md",
)
# Additional skills authored under .agents/skills/<name>/SKILL.md and copied to every host
# location and into the OpenAI plugin. The standalone ZIPs and prompt_optimizer.md stay
# optimizer-only.
EXTRA_SKILLS = ("prompt-optimizer-grill",)
HOST_SKILL_ROOTS = (
    ROOT / ".claude" / "skills",
    ROOT / ".github" / "skills",
    PLUGIN_DIR / "skills",
)
# The scoring rubric is authored once and spliced between these markers in every skill that
# scores prompts, so the optimizer and the grill can never disagree about the numbers.
RUBRIC = ROOT / ".agents" / "rubric" / "prompt-rubric.md"
RUBRIC_BLOCK = re.compile(r"(<!-- rubric:start -->\n).*?(<!-- rubric:end -->)", re.DOTALL)
GENERATED_NOTICE = (
    "<!-- Generated from .agents/skills/prompt-optimizer/SKILL.md. "
    "Edit that source, then run python scripts/build_skill_packages.py. -->\n\n"
)
FRONTMATTER = re.compile(
    r"\A---\r?\n(?P<metadata>.*?)\r?\n---\r?\n(?P<body>.+)\Z",
    re.DOTALL,
)


def parse_skill(text: str, expected: str = SKILL_DIR.name) -> tuple[dict[str, str], str]:
    """Parse the deliberately simple, single-line metadata used by this skill."""
    match = FRONTMATTER.match(text)
    if not match:
        raise ValueError("SKILL.md must start with YAML frontmatter and a non-empty body")

    metadata: dict[str, str] = {}
    for line in match.group("metadata").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"unsupported frontmatter line: {line!r}")
        key, value = line.split(":", 1)
        metadata[key.strip()] = value.strip().strip("\"'")

    for required in ("name", "description"):
        if not metadata.get(required):
            raise ValueError(f"SKILL.md frontmatter is missing {required!r}")

    name = metadata["name"]
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError("skill name must be lowercase kebab-case without edge/double hyphens")
    if len(name) > 64:
        raise ValueError("skill name must be at most 64 characters")
    if len(metadata["description"]) > 1024:
        raise ValueError("skill description must be at most 1024 characters")
    if len(metadata["description"]) > 200:
        raise ValueError("skill description exceeds Claude's 200-character limit")
    if name != expected:
        raise ValueError(f"skill name {name!r} must match directory {expected!r}")

    return metadata, match.group("body").rstrip() + "\n"


def with_rubric(text: str) -> str:
    """Replace the block between the rubric markers with the shared rubric."""
    if not RUBRIC_BLOCK.search(text):
        raise ValueError("skill is missing its <!-- rubric:start --> / <!-- rubric:end --> markers")
    rubric = RUBRIC.read_text(encoding="utf-8").rstrip() + "\n"
    return RUBRIC_BLOCK.sub(lambda m: m.group(1) + rubric + m.group(2), text)


def canonical_text() -> tuple[str, dict[str, str], str]:
    text = with_rubric(CANONICAL.read_text(encoding="utf-8"))
    metadata, body = parse_skill(text)
    return text.rstrip() + "\n", metadata, body


def extra_skill_path(name: str) -> Path:
    return ROOT / ".agents" / "skills" / name / "SKILL.md"


def extra_skill_texts() -> dict[str, str]:
    """Read and validate each extra skill; return its canonical text keyed by skill name."""
    texts: dict[str, str] = {}
    for name in EXTRA_SKILLS:
        text = with_rubric(extra_skill_path(name).read_text(encoding="utf-8"))
        parse_skill(text, expected=name)
        texts[name] = text.rstrip() + "\n"
    return texts


def generated_files(text: str, body: str) -> dict[Path, str]:
    rendered_standalone = GENERATED_NOTICE + body
    # The canonical files are written too, so the spliced rubric is on disk for clients that
    # read .agents/skills/ directly.
    files = {STANDALONE: rendered_standalone, CANONICAL: text}
    files.update({path: text for path in GENERATED_SKILL_PATHS})
    for name, extra in extra_skill_texts().items():
        files[extra_skill_path(name)] = extra
        files.update({root / name / "SKILL.md": extra for root in HOST_SKILL_ROOTS})
    return files


def write_generated(files: dict[Path, str]) -> None:
    for path, content in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")


def check_generated(files: dict[Path, str]) -> list[str]:
    errors = []
    for path, expected in files.items():
        if not path.exists():
            errors.append(f"missing generated file: {path.relative_to(ROOT)}")
        elif path.read_text(encoding="utf-8") != expected:
            errors.append(f"stale generated file: {path.relative_to(ROOT)}")
    return errors


def validate_manifests(metadata: dict[str, str]) -> list[str]:
    errors: list[str] = []
    plugin_manifest_path = PLUGIN_DIR / "plugin.json"
    try:
        plugin = json.loads(plugin_manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"invalid plugin manifest {plugin_manifest_path.relative_to(ROOT)}: {exc}"]

    if plugin.get("name") != metadata["name"]:
        errors.append("OpenAI plugin name must match the canonical skill name")
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(plugin.get("version", ""))):
        errors.append("OpenAI plugin manifest must contain a semantic version")
    if not plugin.get("description"):
        errors.append("OpenAI plugin manifest is missing description")

    try:
        marketplace = json.loads(MARKETPLACE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return errors + [f"invalid marketplace manifest {MARKETPLACE.relative_to(ROOT)}: {exc}"]

    entries = marketplace.get("plugins", [])
    matching = [entry for entry in entries if entry.get("name") == plugin.get("name")]
    if len(matching) != 1:
        errors.append("marketplace must contain exactly one entry for the OpenAI plugin")
    else:
        source = matching[0].get("source", {})
        if source.get("source") != "local":
            errors.append("repo marketplace plugin source must be local")
        if source.get("path") != "./plugins/prompt-optimizer":
            errors.append("marketplace source path must target ./plugins/prompt-optimizer")
        if not matching[0].get("interface", {}).get("displayName"):
            errors.append("marketplace entry must provide interface.displayName")

    return errors


def zip_entries(files: Iterable[tuple[str, bytes]]) -> bytes:
    """Create a reproducible ZIP with stable timestamps and sorted entries."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, content in sorted(files):
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, content)
    return buffer.getvalue()


def package_archives(skill_text: str, plugin_manifest: bytes) -> dict[str, bytes]:
    skill_bytes = skill_text.encode("utf-8")
    plugin_files = [("plugin.json", plugin_manifest)]
    canonical = {PLUGIN_DIR / "skills" / SKILL_DIR.name / "SKILL.md": skill_bytes}
    canonical.update(
        {
            PLUGIN_DIR / "skills" / name / "SKILL.md": extra.encode("utf-8")
            for name, extra in extra_skill_texts().items()
        }
    )
    for path in sorted(PLUGIN_DIR.rglob("*")):
        if path.is_file() and path.name != "plugin.json":
            relative = path.relative_to(PLUGIN_DIR).as_posix()
            # SKILL.md comes from canonical text, not disk, so a CRLF checkout cannot
            # make the archive differ from the canonical LF text.
            content = canonical.get(path)
            if content is None:
                content = path.read_bytes()
            plugin_files.append((relative, content))

    return {
        "prompt-optimizer-agent-skill.zip": zip_entries(
            [("prompt-optimizer/SKILL.md", skill_bytes)]
        ),
        "prompt-optimizer-gemini-app.zip": zip_entries([("SKILL.md", skill_bytes)]),
        "prompt-optimizer-openai-plugin.zip": zip_entries(plugin_files),
    }


def validate_archives(archives: dict[str, bytes], skill_text: str) -> list[str]:
    expected = {
        "prompt-optimizer-agent-skill.zip": {"prompt-optimizer/SKILL.md"},
        "prompt-optimizer-gemini-app.zip": {"SKILL.md"},
        "prompt-optimizer-openai-plugin.zip": {
            "plugin.json",
            "skills/prompt-optimizer/SKILL.md",
            *(f"skills/{n}/SKILL.md" for n in EXTRA_SKILLS),
        },
    }
    errors: list[str] = []
    for filename, payload in archives.items():
        with zipfile.ZipFile(io.BytesIO(payload)) as archive:
            names = set(archive.namelist())
            if names != expected[filename]:
                errors.append(f"unexpected files in {filename}: {sorted(names)}")
            skill_entries = [name for name in names if name.endswith("SKILL.md")]
            wanted = 1 + (len(EXTRA_SKILLS) if filename.endswith("openai-plugin.zip") else 0)
            if len(skill_entries) != wanted:
                errors.append(f"{filename} must contain exactly {wanted} SKILL.md file(s)")
            for name in skill_entries:
                owner = name.split("/")[-2] if "/" in name else SKILL_DIR.name
                texts = {SKILL_DIR.name: skill_text, **extra_skill_texts()}
                if archive.read(name).decode("utf-8") != texts.get(owner):
                    errors.append(f"{filename} contains a stale skill copy")
            if filename.endswith("openai-plugin.zip"):
                try:
                    plugin = json.loads(archive.read("plugin.json"))
                except (KeyError, json.JSONDecodeError) as exc:
                    errors.append(f"invalid plugin.json in {filename}: {exc}")
                else:
                    if plugin.get("name") != "prompt-optimizer":
                        errors.append(f"unexpected plugin name in {filename}")
    return errors


def build(outdir: Path) -> list[Path]:
    text, metadata, body = canonical_text()
    errors = validate_manifests(metadata)
    if errors:
        raise ValueError("\n".join(errors))

    write_generated(generated_files(text, body))
    manifest = (PLUGIN_DIR / "plugin.json").read_bytes()
    archives = package_archives(text, manifest)
    archive_errors = validate_archives(archives, text)
    if archive_errors:
        raise ValueError("\n".join(archive_errors))

    outdir.mkdir(parents=True, exist_ok=True)
    paths = []
    for filename, payload in archives.items():
        destination = outdir / filename
        destination.write_bytes(payload)
        paths.append(destination)
    return paths


def check() -> list[str]:
    text, metadata, body = canonical_text()
    errors = check_generated(generated_files(text, body))
    errors.extend(validate_manifests(metadata))

    try:
        manifest = (PLUGIN_DIR / "plugin.json").read_bytes()
        archives = package_archives(text, manifest)
        errors.extend(validate_archives(archives, text))
    except (OSError, ValueError, zipfile.BadZipFile) as exc:
        errors.append(f"package build check failed: {exc}")

    if errors:
        return errors
    with tempfile.TemporaryDirectory(prefix="prompt-optimizer-check-") as temporary:
        archive_paths = []
        for filename, payload in archives.items():
            destination = Path(temporary) / filename
            destination.write_bytes(payload)
            archive_paths.append(destination)
        if len(archive_paths) != 3:
            errors.append(f"expected 3 archives, built {len(archive_paths)}")
        for path in archive_paths:
            if not zipfile.is_zipfile(path):
                errors.append(f"not a valid ZIP archive: {path.name}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--check",
        action="store_true",
        help="check generated files and package structures without modifying the repo",
    )
    parser.add_argument(
        "--outdir",
        type=Path,
        default=ROOT / "dist",
        help="directory for generated ZIP packages (default: dist/)",
    )
    args = parser.parse_args()

    try:
        if args.check:
            errors = check()
            if errors:
                print("Validation failed:", file=sys.stderr)
                for error in errors:
                    print(f"- {error}", file=sys.stderr)
                return 1
            print("Generated files, manifests, and all 3 ZIP package structures are valid.")
            return 0

        paths = build(args.outdir)
    except (OSError, ValueError, zipfile.BadZipFile) as exc:
        print(f"Build failed: {exc}", file=sys.stderr)
        return 1

    for path in paths:
        print(path.relative_to(ROOT) if path.is_relative_to(ROOT) else path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
