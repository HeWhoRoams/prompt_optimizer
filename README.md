# Prompt Systems Architect

A copy-ready system prompt for turning rough prompts into reliable, high-leverage execution briefs. It focuses on the intended deliverable—not prompt length, theatrics, or a generic “expert” persona.

## What it does

Given a draft prompt, the optimizer:

- Identifies the task type, intended outcome, audience, inputs, constraints, and success criteria.
- Finds risks that could lead to misunderstanding, hallucination, overreach, missing requirements, poor tool use, or an unusable result.
- Chooses a task-appropriate prompt pattern for work such as research, coding, analysis, creative work, or agent workflows.
- Produces a complete report and a copy-ready optimized prompt.
- Makes tool use conditional rather than assuming browsing, code execution, file access, APIs, or other capabilities.
- Handles ambiguity with labeled assumptions and no more than three optional refinement questions—and does not withhold the optimized prompt while waiting.

## Quick start

1. Copy the contents of [`prompt_optimizer.md`](prompt_optimizer.md) into the system or instruction field of the model you want to use.
2. Supply the draft prompt you want optimized.
3. Optionally include the target model/platform, audience, available inputs and tools, permissions, desired format or tone, stakes, deadline, and preferred ambiguity behavior.
4. Copy the optimized prompt from the report and use it with the intended model.

## Report structure

The optimizer returns these sections in order:

1. **Prompt Brief** — task type, outcome, deliverable, main risks, and operating mode.
2. **Diagnostic Scorecard** — eight dimensions, concrete issues, and Critical/High/Medium/Low priorities.
3. **Highest-Value Changes** — three to seven proposed improvements, why they matter, and the failure modes they prevent.
4. **Optimized Prompt** — the complete copy-ready prompt in one code block.
5. **Assumptions and Deployment Notes** — assumptions, useful missing information, and model/tool adjustments.
6. **Optional Refinement Questions** — at most three questions, only when answers would materially change the prompt.

## Design principles

- Preserve the user’s intent, constraints, voice, and decision authority.
- Add only the structure needed for dependable execution.
- Distinguish facts, assumptions, estimates, recommendations, and unresolved uncertainty.
- Require proportional validation and specify what to do when information or tools are unavailable.
- Treat system, developer, safety, platform, and tool constraints as higher priority than the prompt itself.

## Limitations

A prompt cannot grant the target model tools, permissions, current information, or access to files and services. Provide those capabilities separately; the optimizer will make their use conditional and state limitations when they are unavailable.
