# Remediation plan: code review of PR #2 (`81bcdf6...2b42455`)

**Status (2026-12-09):** P0 is done (commit b42b8d8: `.gitattributes`, plugin SKILL.md built from canonical text, CRLF regression test). Everything else is still open. Later work added a second skill and a shared rubric, which the generator refactor in P2 should account for (extra skills, the rubric splice, and the canonical files now being build outputs).

Findings come from the two-axis review (Standards, Spec). Items are ordered by priority. Each has a fix and a check that fails if the fix is wrong.

## P0 — Windows validation fails (Spec)

**Cause (confirmed in code).** `write_generated` writes LF (`newline="\n"`), and `read_text` normalizes line endings, so the generated-copy check passes. `package_archives` reads the plugin `SKILL.md` with `read_bytes()` (`build_skill_packages.py:153`). With `core.autocrlf=true` that file is CRLF on disk, so it differs from the LF canonical text in `validate_archives`. `--check` and 2 of 7 tests fail.

**Fix 1 — `.gitattributes` (the requested fix).** Add at the repo root:

```gitattributes
* text=auto eol=lf
*.zip binary
```

Then renormalize once: `git add --renormalize .`, and re-checkout the working tree (`git rm --cached -r . && git reset --hard`, or delete and re-clone). Commit `.gitattributes` and any renormalized files together.

**Fix 2 — make the code independent of checkout settings.** `.gitattributes` protects checkouts but not a user who copies files by hand. In `package_archives`, build the plugin `SKILL.md` entry from `skill_text.encode("utf-8")` rather than `read_bytes()`. Keep `read_bytes()` for `plugin.json`. Decide whether it is normalized too (see P2 item 4).

**Check.** On Windows with `core.autocrlf=true`, a fresh clone must pass `python scripts/build_skill_packages.py --check` and `python -m unittest discover -s tests`. Add a test that writes a CRLF copy of one generated file and asserts `check()` still behaves deterministically (reports drift, or passes if normalized, whichever Fix 2 decides).

## P1 — Claims outrun evidence (Spec)

1. **`skills-ref validate` is not reproducible.** Add a CI step that runs it, or reword the PR/README to say it was a manual run. Prefer the CI step if `skills-ref` installs from PyPI or npm without credentials.
2. **Smoke tests live only in prose.** Add a dated, per-row evidence column to the matrix in `docs/compatibility.md` (tool, tool version, command, result). Replace the single "Last checked" date with a per-row date.
3. **Codex user scope.** The README's user-scope example targets Codex, but the doc says user-profile install is untested. Either test it and record it, or remove Codex from the user-scope example.
4. **Unexercised routes read as supported.** Rename the "Native path" and "Generated adapter" labels for Copilot, Anthropic API, OpenAI API and Claude upload to "Documented, untested", matching the doc's own caveats.
5. **Gemini CLI.** Keep the discovery result, but mark the `--scope user` command as "not claimed" next to the command itself, not only in prose.
6. **Untested adapters.** Add one structural test each for the OpenAI plugin zip and the Gemini Apps zip, covering entry names and manifest fields. `validate_archives` already checks some of this; make the test assert it.

## P2 — Generator structure (Standards, judgement calls)

All edits are in `scripts/build_skill_packages.py` unless noted. Do these as one refactor commit after P0, with the tests above as the safety net.

1. **One source for names.** Define `NAME = SKILL_DIR.name` and use it in `validate_manifests`, `validate_archives` and the archive filenames.
2. **One archive spec.** Replace the two parallel dicts with a single module-level mapping from archive filename to its entry layout. `package_archives` and `validate_archives` both read it. This also removes the `endswith("openai-plugin.zip")` switch (give the spec a `has_manifest` flag) and the `len(archive_paths) != 3` guard (use `len(ARCHIVES)`).
3. **Drop redundant checks.** Remove the repeated `zipfile.is_zipfile` in `check()` if `validate_archives` already opens each archive as a ZIP.
4. **Shared build path.** Extract one `render_archives(skill_text) -> dict[str, bytes]` used by both `build()` and `check()`. Decide here whether the plugin manifest bytes are normalized (see P0 Fix 2).
5. **Named types.** Replace `canonical_text()`'s 3-tuple with a small `NamedTuple` or dataclass (`Skill(text, metadata, body)`). Leave `parse_skill`'s `dict[str, str]` alone; it mirrors YAML frontmatter, and a type there is Speculative Generality.
6. **Drop `zip_entries`'s generic `Iterable`** to `list[tuple[str, bytes]]`, or inline it if it has one caller.
7. **Counts in prose and tests.** Make the "3 ZIP" string in `main()` and the test use `len(ARCHIVES)`. Make the eval-count test derive its numbers from `evals/rubric.md`, or drop the rubric's numbers and say "all cases".
8. **Do not split the file.** Divergent Change is real, but at about 280 lines one file is cheaper than four. Revisit at roughly 500 lines or a fourth provider.

## P3 — Docs and CI

1. **README "Source of truth".** Say that `--check` also validates manifests and archive layouts, not only generated-copy drift.
2. **CI whitespace check.** `fetch-depth: 2` plus `git diff --check HEAD^ HEAD` checks only the merge commit against its first parent. For PRs, use `git diff --check origin/${{ github.base_ref }}...HEAD` with `fetch-depth: 0` (or fetch the base ref). Keep the current form for pushes to `main`.
3. **CI matrix.** Add `windows-latest` to the validation job so P0 cannot regress unnoticed.
4. **`plugin.json` license metadata.** Not reviewed. Read it and confirm it does not imply a license that does not exist (the PR says none was added).

## Order and commits

1. `.gitattributes` + renormalize + P0 Fix 2 + the CRLF test + Windows in CI matrix (P0, P3.3).
2. P2 refactor (tests from step 1 must stay green).
3. P1 doc, evidence and CI-step changes.
4. P3.1, P3.2, P3.4.

Skipped on purpose: splitting the generator into modules, and a typed `parse_skill` return. Add them when the file or the number of providers grows.
