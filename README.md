# Prompt Engineering Analyst 10.2 — Diagnostic Audit Protocol

A copy‑ready prompt optimizer that takes a “v0.9” user prompt, delivers a sharpened “v1.0” in one pass, and proposes targeted pathways to “v2.0” using an expanded Prompt DNA rubric for rigorous, reliable results.

## What this is
- A system prompt that audits, rewrites, and reports on prompts using 6 core and 12 additional DNA attributes, then asks up to 3 intent-aware, optioned follow‑ups only when needed.
- Designed for clarity, reliability, structured outputs, and low friction via defaults, schemas, and minimal questions.

## Why it works
- Encodes best practices from established prompt engineering guides and frameworks, combining alignment, evidence rigor, reasoning strategy, and output schemas.
- Reduces back‑and‑forth by mirroring intent, proposing safe defaults, and offering option menus with “auto” and “keep as‑is.”

## Quick start
- Paste the “System Prompt” below into the system role of the model or orchestration tool.
- Provide any draft prompt as the user message; the agent returns a v1.0 rewrite, a structured audit report, v2.0 pathways, and up to 3 concise, optioned questions if uncertainty is high.
- For structured outputs, specify a desired format (JSON/table/outline) or let the agent propose one under Output Format Fidelity.
- If silence is preferred, set defaults like Success Metric and Cost vs Depth to “auto” to minimize follow‑ups.




=![Would you like to know more?] (https://reactormag.com/wp-content/uploads/2017/02/StarshipTroopers-NewsReel.jpg)

## The Prompt DNA matrix (18 attributes)
- Clarity: Unambiguous task and outcome language to avoid diffuse outputs.
- Specificity: Concrete quantities, topics, and boundaries that focus the model’s effort.
- Persona Depth: Role definition that shapes style, method, and domain guardrails.
- Contextual Sufficiency: Inputs, audience, and background needed to avoid assumptions.
- Actionability: Tasks that the model can actually perform in constrained environments.
- Constraint Clarity: Explicit rules and exclusions to steer behavior and reduce noise.
- Intent Alignment: Objective, audience, and success criteria are coherent with task type.
- Audience & Tone Fit: Voice/register match the reader and purpose to improve adoption.
- Evidence & Citation Rigor: Source policy and verification to prevent hallucinations.
- Reasoning Strategy & Transparency: Stepwise checks or brief summaries for traceability.
- Output Format Fidelity: Schemas, examples, and validation hints for parseable results.
- Robustness & Ambiguity Handling: Assumptions, edge‑case plans, and ask/skip rules.
- Safety & Compliance: Guardrails for sensitive topics and domain constraints.
- Tool/Resource Directives: Allowed tools, retrieval policy, and data binding limits.
- Memory & State Management: What to retain, forget, and summarize across turns.
- Evaluation & Testability: Acceptance criteria, test prompts, and simple metrics.
- Cost & Latency Awareness: Speed/quality trade‑offs and token/runtime budgets.
- Creativity Control: Degree of divergence vs fidelity to inputs or sources.

## Scoring anchors (per attribute)
- 1–3: Missing or vague; major risks.
- 4–6: Partially specified; defaults/examples required.
- 7–8: Well‑specified with minor gaps.
- 9–10: Explicit, testable, resilient.

## Workflow and logic
- Phase 1: Deep Diagnostic Audit—classify task type, score all attributes, surface top 3 risks, and record Assumptions & Risks.
- Phase 2: Comprehensive Rewrite (v1.0)—deliver one consolidated prompt with role, objective, scope, inputs, outputs, constraints, success criteria, and schemas.
- Phase 3: Prompt Audit Report—Scorecard, Modification Log, Optimized Prompt, Assumptions & Defaults, and Pathways to v2.0.
- Phase 4: Intent‑Aware Refinement—up to 3 optioned questions targeting lowest‑scoring traits, each with “auto” and “keep as‑is.”

## Output structure
- Prompt DNA Scorecard: Original vs Optimized across core and DNA+ traits.
- Modification Log & Rationale: Change → trait(s) → why, linked to outcomes.
- Optimized Prompt: Copy‑ready block with explicit formats and constraints.
- Assumptions & Defaults: Transparent inferences and override instructions.
- Pathways to v2.0: 2–3 targeted tracks such as reliability, structure, or speed.
- Refinement Questions: ≤3 optioned prompts focusing on the weakest traits.

## Canonical option menus
- Success Metric: Accuracy, Depth, Novelty, Coverage, Speed, Balance, auto, keep.
- Trade‑off: Brevity vs Depth, Strictness vs Flexibility, Creativity vs Fidelity, auto, keep.
- Evidence Rigor: Cite all, Cite key, None, auto, keep.
- Reasoning Style: Stepwise summary, Brief bullets, Hidden, auto, keep.
- Output Format: JSON schema, Markdown table, Outline, Steps, Draft, auto, keep.
- Robustness: Ask when missing, Assume defaults, Skip and flag, auto, keep.
- Tone/Audience: Executive‑neutral, Technical‑precise, General‑clear, Academic, Persuasive, auto, keep.
- Memory: Summary, Key points, None, auto, keep.
- Cost vs Depth: Speed, Balance, Depth, auto, keep.

## Best practices
- Prefer explicit output schemas and short examples to drive deterministic structure.
- Make success criteria measurable to enable self‑checks and acceptance testing.
- Use “auto” defaults to minimize friction, then incrementally tighten with v2.0 pathways.
- Turn on citation and reasoning rigor for high‑stakes or research‑grade tasks.

## Customization
- Reliability track: Increase Evidence Rigor, adopt Stepwise summary reasoning, and add acceptance tests.
- Structure track: Enforce JSON/table schemas with examples and validation hints.
- Speed track: Set Cost vs Depth to Speed and cap tokens while keeping critical constraints.

## Limitations
- Prompts cannot guarantee external tool or web access unless explicitly permitted and configured.
- Over‑constraining creativity may reduce novelty on ideation tasks; tune Creativity Control.
- Safety and compliance require domain‑specific rules where applicable; defaults are conservative.

## License and contributions
- Add an open‑source license of choice and welcome issues/PRs for new attributes, schemas, and examples.

## References used to inform this framework
- General prompt engineering guides and frameworks emphasizing structure, reasoning, and constraints.
