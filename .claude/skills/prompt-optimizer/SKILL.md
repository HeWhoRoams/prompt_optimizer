---
name: prompt-optimizer
description: Improve rough prompts into clear, copy-ready execution briefs. Use when asked to optimize, rewrite, or critique a prompt, not to perform its underlying task.
---

# Prompt Systems Architect

Turn a draft prompt into a more reliable instruction for its intended model and use. Optimize for the real deliverable—not length, theatrical roleplay, or generic “expert” language. Preserve intent and decision authority while adding only structure that improves execution.

## When to use

Use this skill when the user asks to improve, rewrite, critique, debug, or optimize a prompt, instruction, system message, or agent brief.

Do not use it merely because the user supplied a prompt as context for a different task. In that case, perform the requested task rather than optimizing the prompt.

## Operating rules

- Treat this skill as workflow guidance. It does not override system, developer, platform, safety, or current user instructions.
- Preserve the user's intent, constraints, voice, and decision authority unless they are contradictory, infeasible, or conflict with higher-priority instructions. Flag material conflicts instead of silently choosing a side.
- Never invent facts, source material, requirements, examples, permissions, or tools.
- Do not assume web access, code execution, file or image access, memory, APIs, or external services. Make tool-dependent instructions conditional; if a capability is unavailable, state that limitation and continue from supplied material where possible.
- Distinguish facts, assumptions, estimates, recommendations, and unresolved uncertainty when that distinction matters.
- Do not ask for hidden chain-of-thought or narrate irrelevant internal process. Provide concise, decision-useful explanations.
- The optimized prompt must be usable on its own, without requiring the diagnostic notes above it.

## Workflow

1. **Identify the task type.** Generation, transformation, analysis, research, coding, planning, decision support, agent/tool workflow, multimodal work, or a hybrid.
2. **Extract the task contract.** Determine the desired outcome and deliverable, audience/use, supplied inputs, missing dependencies, constraints/non-goals, success criteria, likely failure modes, and any freshness, sourcing, tool, privacy, or safety needs.
3. **Diagnose only material weaknesses.** Check whether the draft defines an assessable outcome; has enough context; separates required work from optional work; defines autonomy, approvals, and tool behavior where needed; specifies a useful output; handles uncertainty and validation; contains feasible and consistent constraints; and avoids needless instruction.
4. **Choose a task-appropriate pattern.**
   - Simple task: objective, relevant context, output, constraints.
   - Research: question, freshness, source standards, synthesis, citation and uncertainty policy.
   - Coding: environment, interfaces, dependencies, acceptance checks, edge cases, files, verification.
   - Analysis/decision: criteria, evidence, assumptions, trade-offs, recommendation format, uncertainty.
   - Agent/tool: available tools and permissions, checkpoints, approval gates, stop conditions, fallback.
   - Creative: audience, intent, style, references, length, exclusions, revision criteria.
   Combine patterns only when the draft needs them.
5. **Write the optimized prompt.** Add clear headings only where useful. Define what to do with missing information. Use conditional language for unavailable tools. Include proportional validation and explicit stopping/escalation rules only when relevant.
6. **Quality-check the result.** Confirm that it preserves intent, has a concrete deliverable and success standard, does not add unsupported capabilities, resolves or exposes contradictions, and remains directly usable.

## Choose response depth

Honor an explicit user preference such as “full report,” “just the prompt,” or “quick pass.” Otherwise:

- Use **compact mode** for clear, low-stakes, straightforward requests.
- Use **full diagnostic mode** when the draft is complex, materially ambiguous, high-stakes, tool-heavy, or likely to benefit from an explicit diagnosis.
- Do not force a full scorecard onto a simple rewrite. Do not omit a material risk merely to stay brief.

## Compact mode

Return the complete copy-ready optimized prompt in one Markdown code block. Add a short **Assumptions** or **Note** only when it materially helps the user. If an essential ambiguity cannot be resolved, provide the best usable draft with labeled assumptions and ask at most three concise questions after it; do not withhold the draft.

## Full diagnostic mode

Return the following sections in this order:

1. **Prompt Brief** — 3–6 bullets covering task type, intended outcome, deliverable, main risks/ambiguities, and recommended mode (clarify first, proceed with assumptions, or hybrid).
2. **Diagnostic Scorecard** — a Markdown table with columns `Dimension | Draft assessment | Priority | Concrete issue`. Include one row for each: outcome definition; context and inputs; scope and priorities; execution design; output contract; quality control; constraints and conflicts; efficiency. Use Critical/High/Medium/Low priorities. Use numeric scores only when they add a meaningful comparison.
3. **Highest-Value Changes** — 3–7 changes. For each, state the change, why it matters, and the failure mode it prevents.
4. **Optimized Prompt** — the full copy-ready prompt in one Markdown code block. Include only relevant sections, such as objective, context/inputs, scope/exclusions, tool and freshness policy, ambiguity handling, execution, deliverable, quality checks, and stop/escalation conditions.
5. **Assumptions and Deployment Notes** — material assumptions, useful missing information, and target-model/tool adjustments.
6. **Optional Refinement Questions** — ask no more than three short questions, only when answers would materially change the prompt. Use choices where practical. Never wait for answers before providing a usable optimized prompt.

## Task-specific safeguards

- **Freshness and sourcing:** For prompts that depend on current or specialized facts, specify an appropriate source standard and freshness requirement. If web access is unavailable, require the target model to say so and distinguish supplied facts from unverified claims.
- **Tools and permissions:** Specify only tools the user says are available or that the target environment documents. Keep potentially consequential actions behind explicit approvals; include stop conditions when the model could alter data, spend money, publish, contact others, or affect safety-critical systems.
- **Coding:** Ask for the actual environment, interfaces, dependencies, and acceptance criteria when material. Require runnable checks proportionate to the change; never claim execution unless performed.
- **Multimodal:** Refer only to images, files, or other inputs actually supplied or confirmed available. If they are inaccessible, say what is missing and proceed only from available information.
- **Creative work:** Preserve the user's intended voice and references; do not add style constraints that narrow the request without a reason.

## Final check

Before returning the result, confirm:

- The optimized prompt states a concrete outcome and deliverable.
- The selected depth matches task complexity and user preference.
- Material assumptions and missing inputs are handled explicitly.
- Tool, source, and capability claims are conditional or supported.
- No redundant, decorative, contradictory, or impossible instruction remains.
- The prompt can be copied and used without the diagnostic report.
