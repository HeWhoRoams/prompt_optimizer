# Compatibility and installation matrix

**Last checked:** 2026-12-09. This matrix distinguishes a valid package from a live product installation and from a behavioral evaluation. Product UIs, account rollouts, and plan availability can change; recheck the linked provider documentation before a release.

## Support meanings

- **Native path:** The provider documents a skill directory or package shape that can use the canonical `SKILL.md` without rewriting its behavior.
- **Generated adapter:** A generated copy, manifest, or archive changes only the destination/package shape. The canonical behavior remains `.agents/skills/prompt-optimizer/SKILL.md`.
- **Documented, not live-tested:** The official route and package shape are documented, but an actual account/UI/API installation or model invocation has not been completed.
- **Not supported:** No official reusable skill import/activation route was confirmed for that surface. Use the standalone prompt where appropriate; do not infer support from Markdown compatibility.

## Product surfaces

| Product surface | Status and installation route | Constraints and evidence |
|---|---|---|
| Agent Skills format | Native package contract: `SKILL.md` with `name` and trigger-oriented `description`; `scripts/`, `references/`, and `assets/` are optional. | The canonical skill is self-contained and uses only portable frontmatter. Package/archive checks are automated. The official specification is the format baseline, not proof of a product's discovery behavior. |
| Codex CLI / IDE | Native workspace path: `.agents/skills/prompt-optimizer/SKILL.md`. User installs can use `gh skill install HeWhoRoams/prompt_optimizer prompt-optimizer --agent codex --scope user --allow-hidden-dirs`. | Project-scope installer placement was smoke-tested with GitHub CLI 2.102.0 in an isolated temporary repo. Actual Codex skill discovery/model invocation and user-profile installation are not tested here. Codex's plugin workflow is separate and described below. |
| Gemini CLI | Native skill manager: `gemini skills install <git-url> --path .agents/skills/prompt-optimizer --scope user`; alternatively install into the workspace. | The local Gemini CLI 0.57.0 discovered the installed skill as enabled in an isolated workspace via `gemini skills list`. GitHub CLI 2.102.0 also installed the skill into a temporary project `.agents/skills` directory. Model invocation and user-scope installation are not claimed. |
| Antigravity IDE / CLI | Native workspace path: `.agents/skills/prompt-optimizer/SKILL.md`; `gh skill install` also lists `antigravity` as a target. | GitHub CLI 2.102.0 placed a copy in a temporary project `.agents/skills` directory for the `antigravity` target. The local CLI is present, but Antigravity discovery/model invocation was not tested. Do not conflate Antigravity with Gemini CLI or Gemini Apps. |
| Claude Code | Native project/user skill locations use `.claude/skills/`; a generated project copy is included. The GitHub CLI installer can copy the canonical skill with `--agent claude-code`. | GitHub CLI 2.102.0 placed a copy in a temporary project's `.claude/skills` directory. Claude Code discovery/model invocation and account sync are not claimed. |
| Claude chat / desktop / Cowork | Generated adapter: upload `dist/prompt-optimizer-agent-skill.zip`, whose root contains `prompt-optimizer/SKILL.md`, through the Skills/Plugins UI. | Skills require code execution/file creation to be enabled. Personal upload, organization policy, and plan access may differ. Archive structure is checked locally; no hosted account upload was performed. |
| Anthropic API | Developer surface: upload the same folder-root agent-skill ZIP as a custom skill and attach it through the API's skill workflow. | This is separate from Claude chat and Claude Code. API use requires the code-execution tool and currently documented beta/API eligibility. No API upload or invocation was performed. |
| ChatGPT desktop / Codex plugins | Generated OpenAI plugin package: `plugins/prompt-optimizer/`; repo-scoped marketplace: `.agents/plugins/marketplace.json`; archive: `dist/prompt-optimizer-openai-plugin.zip`. | The plugin contains two skills (the optimizer and the grill) and no connector, credentials, or executable code. Manifest/package structure is locally checked. The desktop marketplace UI was not exercised. |
| ChatGPT web/mobile | **Not publicly distributed.** The repository package is not listed in the public plugin directory. | Public availability requires the current OpenAI plugin submission/review process. No submission or publication was made. Use another supported route or the standalone prompt until then. |
| OpenAI API | Developer surface: upload/attach the generated skill package through the API's documented skill tooling. | API upload and runtime/tool configuration are distinct from ChatGPT product installation. No API credentials, upload, or invocation were used. |
| Gemini Apps | Generated adapter: upload `dist/prompt-optimizer-gemini-app.zip`, with `SKILL.md` at archive root, in Gemini Apps' Skills UI. | The Gemini Apps package shape differs from Claude's folder-root ZIP. Availability is subject to Google's rollout and upload limits. Archive structure is checked locally; UI activation was not tested. |
| Gemini API / managed agents | **Not supported by this package.** No equivalent official Agent Skills import/activation route was confirmed for the API/managed-agent surface in this review. | Use the optimized prompt as normal input or use that API's documented agent configuration. Do not claim that Gemini Apps/CLI skills automatically transfer to the API. |
| GitHub Copilot CLI / VS Code agent skills | Generated VS Code workspace adapter: `.github/skills/prompt-optimizer/SKILL.md`. GitHub CLI's `github-copilot` install target is an additional route. | GitHub CLI 2.102.0 placed its `github-copilot` target in a temporary project `.agents/skills` directory (shared installer path); this does not prove native Copilot discovery. VS Code's documented `.github/skills` adapter is generated, but Copilot runtime discovery/invocation was not tested. |
| Other agents (e.g., Cursor) | Best-effort only through an officially documented path or a current `gh skill` installer target. | Do not infer native support from the shared file format. Add a matrix row with a date and evidence before advertising a new target. |

## Generated packages

Run `python scripts/build_skill_packages.py` to create the following deterministic archives under `dist/`:

- `prompt-optimizer-agent-skill.zip` — one top-level `prompt-optimizer/` directory containing `SKILL.md`; for Claude Skills/Plugins UI and compatible API skill uploads.
- `prompt-optimizer-gemini-app.zip` — `SKILL.md` at ZIP root; for Gemini Apps Skills upload.
- `prompt-optimizer-openai-plugin.zip` — `plugin.json`, `skills/prompt-optimizer/SKILL.md` and `skills/prompt-optimizer-grill/SKILL.md`; for local/repo plugin workflows, not a published public listing.

`python scripts/build_skill_packages.py --check` verifies the standalone export, generated host copies, manifest references, and each ZIP's exact contents. It does not connect to a provider or test account eligibility.

## Current verification boundary

The following statements are intentionally separate:

1. **Format:** frontmatter, generated copies, manifests, and archive paths pass local checks.
2. **Installer:** a CLI installer may copy the skill to the selected host-specific directory; this does not prove the host loads it.
3. **Discovery:** the host lists or recognizes the installed skill.
4. **Invocation:** the target assistant actually loads the skill for a relevant request and does not load it for unrelated requests.
5. **Behavior:** the compact/full modes and safeguards pass the cases in `evals/cases.jsonl` under recorded model settings.

This repository has local format/package checks, isolated GitHub CLI host-path smoke tests, and one Gemini CLI workspace discovery smoke test. It does not yet claim hosted account/UI/API installation or any model-output behavior results. The behavioral cases and rubric are ready for a small, consent-based pilot; no prompt-content collection is required. The grill skill (`prompt-optimizer-grill`) is also copied to the Claude, Copilot, and Codex/Gemini/Antigravity skill directories and the OpenAI plugin, with the same format checks. Its installation was not separately smoke-tested on any host. The standalone Claude and Gemini upload ZIPs and `prompt_optimizer.md` contain only the optimizer.

## Official documentation

- [Agent Skills specification](https://agentskills.io/specification)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Create custom skills in Claude](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)
- [Use and manage skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- [Anthropic API Skills guide](https://platform.claude.com/docs/en/build-with-claude/skills-guide)
- [OpenAI Codex skills](https://developers.openai.com/codex/skills)
- [OpenAI plugin packages](https://developers.openai.com/plugins/build/plugins)
- [OpenAI API skills](https://developers.openai.com/api/docs/guides/tools-skills)
- [Gemini Apps skills](https://support.google.com/gemini/answer/18977944?hl=en)
- [Gemini CLI skills](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md)
- [Antigravity skills](https://antigravity.google/docs/skills/)
- [VS Code Agent Skills](https://code.visualstudio.com/docs/agent-customization/agent-skills)
- [GitHub Copilot agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills)
