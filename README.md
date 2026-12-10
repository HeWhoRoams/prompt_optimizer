# Prompt Systems Architect

A reusable prompt optimizer that turns rough prompts into reliable, copy-ready execution briefs. Choose the installed skill for natural invocation in compatible agent environments, or keep using the standalone prompt for models that do not support skills.

## What it does

Given a draft prompt, a rough ask, or a bare idea, the optimizer diagnoses material failure risks, scores the prompt on a fixed rubric, and produces a copy-ready optimized prompt while preserving the user's intent, voice, constraints, and decision authority. It avoids assuming tools or evidence the target model may not have.

- **Compact mode** is the default for clear, low-stakes, straightforward requests: return the optimized prompt and only material notes.
- **Full diagnostic mode** is for complex, ambiguous, high-stakes, tool-heavy, or explicitly requested analysis. It preserves the six-section diagnostic report.
- The user can explicitly request a quick pass, full report, or prompt-only response.
- The skill should not trigger merely because the user supplied a prompt as context; it is for requests to optimize prompts, not to execute the underlying task.

## Two skills

- **`prompt-optimizer`** makes one best attempt and returns a ready prompt, its score before and after, and up to three suggestions ranked by points gained.
- **`prompt-optimizer-grill`** works through those suggestions with you. Each round it scores the prompt, writes the best version it can, asks only the questions worth their points (each with a recommended answer and a "Stop asking me, just go" option), then revises and rescores. When the next question is worth less than 4 points it offers to write the final prompt. The final output adds a rubric for judging the target model's answer.

Both score against one rubric, `.agents/rubric/prompt-rubric.md`: eight weighted dimensions, 0 to 3 each, out of 100. The build script splices it into both skills, and `--check` fails if either copy is stale. The score is a reader's judgement, not a measure of prompt quality.

The grill skill is installed alongside the optimizer in the host skill directories and in the OpenAI plugin. The standalone ZIPs (`prompt-optimizer-agent-skill.zip`, `prompt-optimizer-gemini-app.zip`) and `prompt_optimizer.md` contain only the optimizer. Its source is `.agents/skills/prompt-optimizer-grill/SKILL.md`; edit that and run the build script, as with the optimizer.

## Install and use

### Filesystem-based agent clients

The canonical skill is `.agents/skills/prompt-optimizer/SKILL.md`. This repository also contains generated copies for clients whose project-level skill directories differ:

- `.claude/skills/<skill>/SKILL.md` — Claude Code.
- `.github/skills/<skill>/SKILL.md` — GitHub Copilot and VS Code agent skills.
- `.agents/skills/<skill>/SKILL.md` — Codex, Gemini CLI, Antigravity, and other clients that discover this common location.

`<skill>` is `prompt-optimizer` or `prompt-optimizer-grill`. Install the grill skill the same way as the optimizer, for example `gh skill install HeWhoRoams/prompt_optimizer prompt-optimizer-grill --agent codex --scope user --allow-hidden-dirs`.

For a user-scope install with a current GitHub CLI that includes the preview `gh skill` command, install to a chosen host. The example below targets Codex; change the `--agent` value for `claude-code`, `github-copilot`, `gemini-cli`, or `antigravity` as needed:

```sh
gh skill install HeWhoRoams/prompt_optimizer prompt-optimizer \
  --agent codex --scope user --allow-hidden-dirs
```

`gh skill` is currently a preview feature and its supported agents or flags may change. Use `gh skill install --help` first. The command copies the skill into the host's user or project skills directory; it does not install or configure the model itself.

Gemini CLI can also install the directory directly from this repository:

```sh
gemini skills install https://github.com/HeWhoRoams/prompt_optimizer \
  --path .agents/skills/prompt-optimizer --scope user
```

For the workspace-scoped, in-repository experience, open this repo in a client that discovers the corresponding generated directory. The `.claude`, `.github`, and `plugins/` copies are generated from the canonical skills; do not edit them directly. The `.agents` skill files are the sources, except for the block between the `rubric:start` and `rubric:end` markers, which the build overwrites from the shared rubric.

### Claude chat, desktop, and Cowork

Build the upload packages, then upload `dist/prompt-optimizer-agent-skill.zip` using the current Claude Skills/Plugins UI. The archive contains a top-level `prompt-optimizer/` folder with `SKILL.md`, as required for Claude skill uploads. Skills need Claude code execution/file creation enabled; account and organization settings can affect whether personal upload is available.

### Gemini Apps

Build the upload packages, then upload `dist/prompt-optimizer-gemini-app.zip` in Gemini Apps' Skills UI. This package has `SKILL.md` at the archive root. Gemini Apps is a separate surface from Gemini CLI and the Gemini API; account availability and file-size limits are governed by Google's current rollout and product documentation.

### ChatGPT and Codex plugins

A portable OpenAI plugin package (both skills) is provided in `plugins/prompt-optimizer/`, with a repo-scoped marketplace at `.agents/plugins/marketplace.json`. Open the repository in a compatible Codex/ChatGPT desktop environment and use its plugin marketplace flow to add the repo-scoped marketplace. For a local package ZIP, run the build command and use `dist/prompt-optimizer-openai-plugin.zip` where the host supports local plugin packages.

The plugin is not submitted to the public ChatGPT/Codex plugin directory. Its availability in ChatGPT web/mobile therefore depends on a future directory publication; this repo's local marketplace does not publish it publicly.

### Provider APIs

The agent-skill ZIP is also the separate developer package for skill upload/attachment workflows that accept a single skill directory. API skills are not the same as the consumer chat product: they have separate upload, versioning, account, and runtime requirements. Anthropic API skills require the code-execution tool; OpenAI API skill attachment is a separate developer workflow. No API credentials are included, and no API upload has been performed for this repository.

### Paste-in prompt

For products without a supported skill mechanism, copy `prompt_optimizer.md` into the model's system/instruction field and then provide a draft prompt. This file is generated from the canonical skill and must not be edited by hand.

## Build, validate, and evaluate

Use Python's standard library only:

```sh
python scripts/build_skill_packages.py
python scripts/build_skill_packages.py --check
python -m unittest discover -s tests -v
```

The build updates the generated prompt, host-specific skill copies, and package ZIPs under `dist/`. `--check` verifies source synchronization, manifests, and archive structure without changing the repo. The `.github/workflows/validate-skill.yml` workflow runs the deterministic checks on pull requests and pushes.

`evals/cases.jsonl` contains fourteen positive behavior cases (eleven for the optimizer and three, marked `"skill": "prompt-optimizer-grill"`, for the grill) and two negative trigger cases. `evals/rubric.md` explains how to compare the skill against the legacy prompt on the same model and settings. It is a different rubric from the prompt rubric above: this one judges the skill's behavior, the other scores a prompt. The cases and rubric are an evaluation harness, not reported performance results: no model-output comparison or user pilot has been claimed yet.

`docs/observed-runs.md` records what the skill actually produced for them (model alias, usage, and reviewer notes). `docs/examples.md` shows three worked examples (two thin asks, and a request that depends on material the model cannot see). They live in `evals/examples.json` and are checked by the unit tests for structure, safeguards, and drift from the docs; they are illustrations, not measured model output, and they predate the scored output (they show no score line or point gains).

## Compatibility and evidence

See [`docs/compatibility.md`](docs/compatibility.md) for product-specific install paths, tested package shapes, current account caveats, and the boundary between format validation and live activation. A shared `SKILL.md` format does not mean every provider, app, API, and IDE installs or invokes it the same way.

## Source of truth

Edit `.agents/skills/prompt-optimizer/SKILL.md` for optimizer behavior, `.agents/skills/prompt-optimizer-grill/SKILL.md` for the grill, and `.agents/rubric/prompt-rubric.md` for the scoring rubric both use. Then run `python scripts/build_skill_packages.py` to splice the rubric into both skills and update `prompt_optimizer.md`, the Claude/Copilot/OpenAI package copies, and ZIP archives. Validation fails if a generated copy or package drifts.
