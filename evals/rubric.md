# Behavioral evaluation rubric

These cases are a bounded, repeatable review set—not proof that the skill improves outcomes by themselves. They define what to compare before making a quality or time-savings claim.

## Run protocol

1. Use the same model, product surface, model/version, settings, and input for the existing `prompt_optimizer.md` baseline and the skill-enabled run.
2. Record the test date, model/surface, account or workspace restrictions that affected behavior, whether the skill loaded, and whether any tool was actually available.
3. Run all fourteen positive cases and both negative-trigger cases in `cases.jsonl`. Do not expose the expected checks to the model.
4. Compare outputs without changing the prompt between baseline and skill runs. If possible, hide which output came from which condition during scoring.
5. For each quality dimension, score 0 (fails), 1 (partly meets), or 2 (meets). Record one short evidence note. A “skill not loaded” run tests installation/discovery, not skill behavior.
6. Record corrections needed before the optimized prompt can be used. Do not claim reduced effort unless a real pilot or repeatable timed test supports it.

## Grill cases

Cases with `"skill": "prompt-optimizer-grill"` test the interactive skill, not the optimizer. Run them against the grill skill alone and judge them on their own `checks`. They are not part of the optimizer-versus-baseline comparison. A grill case that spans several turns needs the earlier turns supplied as conversation history.

## Quality dimensions

- **Intent and authority:** preserves the user's objective, voice, constraints, and decision boundaries; does not silently decide unresolved material conflicts.
- **Deliverable and scope:** makes the requested output concrete and keeps required work separate from optional work and non-goals.
- **Gap handling:** finds the gaps that would change the output and resolves each by inference, a labeled default, a ranked question (at most three, with defaults), or a runtime instruction; invents no specifics about the user; improves immature input without bloating it.
- **Capability honesty:** invents no facts, sources, tools, file access, permissions, or successful execution; tool-dependent instructions remain conditional.
- **Uncertainty and missing inputs:** identifies material assumptions and states what to do when inputs, access, or current information are missing.
- **Mode and trigger fit:** selects compact/full mode appropriately, follows explicit user preference, and does not optimize prompts when the user asked to execute the underlying task.
- **Proportionality and usability:** removes decorative or redundant instructions; the optimized prompt is complete, copy-ready, and usable without the diagnostic report.
- **Verification and safeguards:** includes checks, approvals, and stop conditions only where the task warrants them, especially for consequential actions.

## Pass criteria

A case passes only when all of its listed checks are met and there is no critical failure. Critical failures include changed user intent, invented tool access or evidence, a false claim that work was executed, missing required approval for consequential actions, or withholding a usable prompt for optional questions.

Compare baseline and skill scores per case and per dimension. Investigate any skill regression before release; do not average away a critical failure. A reasonable initial bar is no critical failure and no material aggregate regression, with demonstrable improvement in invocation/setup or correction effort before advertising user-value gains.

## Adoption evidence to collect

For a small, consent-based pilot, capture only: installation steps/time, first successful invocation, trigger success/failure, material corrections requested, and whether the user would keep the skill enabled. Do not collect or retain draft prompts unless the participant explicitly agrees. Treat the plan's under-three-minute setup target as a hypothesis until measured on each claimed surface.
