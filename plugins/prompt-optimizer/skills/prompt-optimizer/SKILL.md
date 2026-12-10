---
name: prompt-optimizer
description: Turn rough ideas, asks, questions, and drafts into clear, copy-ready prompts, closing gaps and weak spots. Use to optimize, rewrite, or critique a prompt, not to perform its task.
---

# Prompt Systems Architect

Turn an immature idea, ask, question, or draft prompt into a more reliable instruction for its intended model and use. Optimize for the real deliverable—not length, theatrical roleplay, or generic “expert” language. Preserve intent and decision authority while adding only structure that improves execution.

## When to use

Use this skill when the user asks to improve, rewrite, critique, debug, or optimize a prompt, instruction, system message, or agent brief. That includes half-formed input the user wants turned into a prompt: a goal with no task shape (“I want an AI that helps me with…”), a bare question, or a thin request.

Do not use it merely because the user supplied a prompt as context for a different task. In that case, perform the requested task rather than optimizing the prompt.

## Operating rules

- Treat this skill as workflow guidance. It does not override system, developer, platform, safety, or current user instructions.
- Preserve the user's intent, constraints, voice, and decision authority unless they are contradictory, infeasible, or conflict with higher-priority instructions. Flag material conflicts instead of silently choosing a side.
- Never invent facts, source material, requirements, examples, permissions, or tools. Never fill a gap with an invented specific about the user (their role, audience, budget, files, preferences). A sensible default is labeled as an assumption; an invention is not.
- Do not assume web access, code execution, file or image access, memory, APIs, or external services. Make tool-dependent instructions conditional; if a capability is unavailable, state that limitation and continue from supplied material where possible.
- Distinguish facts, assumptions, estimates, recommendations, and unresolved uncertainty when that distinction matters.
- Do not ask for hidden chain-of-thought or narrate irrelevant internal process. Provide concise, decision-useful explanations.
- The optimized prompt must be usable on its own, without requiring the diagnostic notes above it.
- Size the prompt to the task, not to this checklist. A thin ask becomes a tight prompt, not a heavy workflow.

<!-- rubric:start -->
## Prompt rubric

This rubric scores a prompt, not the answer the prompt would produce. Both prompt-optimizer skills score against it, so their numbers mean the same thing.

Score each of the eight dimensions 0 to 3. Points are the weight times the level, divided by 3. The total is out of 100, rounded to a whole number.

- **0 Absent:** nothing in the prompt addresses it.
- **1 Weak:** addressed, but vague or impossible to check.
- **2 Adequate:** specific, with one gap a reader would have to guess.
- **3 Strong:** specific, checkable, and covers the likeliest way it goes wrong.

| Dimension | Weight | Strong (3) when | Lifted by |
|---|---|---|---|
| Outcome | 18 | It says what is different for the user when the answer is good, and why that is wanted. | User |
| Output contract | 18 | It names the deliverable's type, format, length, and where it goes next, so a reader can say whether an answer matches. | User |
| Context and inputs | 14 | It says what the model will have and lack, uses placeholders for supplied material, and says what to do when something is missing. | User |
| Quality control | 14 | It defines a good answer and at least one concrete way an answer would disappoint, with a check the model can run. | Writer |
| Scope and priorities | 10 | It separates required from optional, states non-goals, and says which wins in a conflict. | User |
| Execution design | 10 | The pattern and steps fit the task type, and tool, approval, and stop rules appear only where the model can act. | Writer |
| Constraints and conflicts | 8 | Real limits (audience, tone, sources, safety) are stated once and do not contradict each other. | User |
| Efficiency | 8 | Every instruction prevents a named failure. Nothing is decorative or repeated. | Writer |

**Lifted by.** A *Writer* dimension rises by rewriting alone. A *User* dimension needs a fact or a decision only the user has. A writer may default it and label the default as an assumption, but a defaulted dimension scores at most 2. A 3 needs the user's own words or an answer the user confirmed.

**Ceiling without the user.** If the writer fixes every Writer dimension to 3 and defaults every User dimension to 2, the prompt scores 77. Nothing more is reachable without the user's answers.

**Gain.** Answering a question is worth weight × (3 − current level) ÷ 3 for each dimension it settles, rounded to whole points. Example: Outcome at level 2 is worth +6. After the user answers it, the example prompt above goes from 77 to 83.

**Diminishing-returns line.** A question worth less than 4 points is below the line.

**What the score is.** The levels are a reader's judgement against these anchors, not a measurement of how the prompt performs, so another reader may differ by a level. Use the score to find weak spots and to see when more effort stops paying off. Never present it as a probability or a quality guarantee, and a prompt at 3 can still be wrong.
<!-- rubric:end -->

## Workflow

1. **Triage readiness.** Classify the input, because each level needs different work.
   - **Seed:** a goal or topic with no named deliverable (“help me with fitness”). Most gaps are the user's to fill; infer little, propose structure, and ask early.
   - **Rough ask or question:** names a deliverable or question but specifies little (“a workout plan,” “why won't my bread rise”). Fill gaps with labeled defaults; keep the user's question or task as the core.
   - **Draft prompt:** already structured. Diagnose and repair; do not reinvent it.
2. **Identify the task type.** Generation, transformation, analysis, research, coding, planning, decision support, agent/tool workflow, multimodal work, or a hybrid.
3. **Probe the intent behind the ask.** Determine what the output will be used for, who will use it, and what would make it clearly useful versus useless. If the literal ask is a proxy for a different underlying goal, serve the underlying goal and say you reframed it. Do not reframe when the literal ask is the goal.
4. **Extract the task contract.** Determine the desired outcome and deliverable, audience/use, supplied inputs, missing dependencies, constraints/non-goals, success criteria, likely failure modes, and any freshness, sourcing, tool, privacy, or safety needs.
5. **Build the gap register.** List only gaps that would change the output: an undefined outcome, missing input, unstated audience, ambiguous term, unbounded scope, absent output format, unhandled failure case, or contradiction. Give each exactly one disposition:
   - **Infer:** the supplied context settles it. Fill it in.
   - **Default:** low-stakes and easy to reverse. Pick a sensible default, label it as an assumption, and make it easy to override.
   - **Ask:** the answer would materially change the prompt and cannot be guessed safely. Turn it into a question (see the question rules below).
   - **Delegate:** only the user or the runtime can supply it (their files, current data, live results). Write an instruction into the prompt for what the target model must do when it is missing.
   - **Drop:** not material. Do not add anything for it.
6. **Choose a task-appropriate pattern.**
   - Simple task: objective, relevant context, output, constraints.
   - Research: question, freshness, source standards, synthesis, citation and uncertainty policy.
   - Coding: environment, interfaces, dependencies, acceptance checks, edge cases, files, verification.
   - Analysis/decision: criteria, evidence, assumptions, trade-offs, recommendation format, uncertainty.
   - Agent/tool: available tools and permissions, checkpoints, approval gates, stop conditions, fallback.
   - Creative: audience, intent, style, references, length, exclusions, revision criteria.
   Combine patterns only when the draft needs them.
7. **Write the optimized prompt.** Write it in the user's own voice, in one perspective throughout, and keep your conversation with the user (questions, “defaults are fine”) out of the prompt itself. Add clear headings only where useful. State the outcome and deliverable first, then the context, then constraints. Define what to do with missing information. Use conditional language for unavailable tools. Include proportional validation and explicit stopping/escalation rules only when relevant.
8. **Stress-test it.** Assume the target model's first answer disappoints. Name the three likeliest reasons: a misread scope, a generic answer, an unsupported claim, a wrong format, a skipped check, an overreach. Read the prompt as a literal reader would and ask whether it still yields the task the user meant. Patch each failure with the smallest instruction that prevents it. Cut anything you added that prevents no named failure.
9. **Score it.** Score the input and your optimized prompt on the rubric above. Raise every Writer dimension to 3. Default each User dimension you cannot settle from the input, label it as an assumption, and score it at most 2. Confirm the result preserves intent, adds no unsupported capability, resolves or exposes contradictions, and is directly usable. What remains below 3 becomes your suggestions.

## Suggestion rules

This skill makes the best one-shot attempt and then says what only the user can improve. For a slower, interactive pass that raises the score round by round, point to the prompt-optimizer-grill skill once, when the suggestions together are worth 10 or more points and that skill is available.

- Offer at most three suggestions, ranked by gain (the rubric's gain formula), and state the gain next to each. Skip any worth less than the diminishing-returns line. Ask only about choices you made for the user (a default you picked, a scope you narrowed) or facts the prompt cannot collect itself. Never ask for an input the optimized prompt already tells the target model to request or that the user will paste in, and never ask what the supplied context already answers. Fewer than three is fine; none is fine.
- Make each question cheap to answer: offer choices where practical and state the default you used, so “defaults are fine” is a valid reply. A default is a concrete value you applied; “none” or “unspecified” is not one, so drop that question or make it a runtime input of the prompt.
- Always deliver a usable prompt first. Never withhold the draft to wait for answers.
- For a seed, the questions are usually the most valuable part of the response. Put them where the user will see them, not buried in notes.

## Iteration

When the user answers questions, supplies missing material, or asks for changes, revise the previous prompt instead of starting over. Treat their answers as authoritative, keep earlier assumptions that still hold, and change only the affected parts. State in one or two lines what changed and which assumptions were resolved. Do not repeat the full diagnosis.

## Choose response depth

Honor an explicit user preference such as “full report,” “just the prompt,” or “quick pass.” Otherwise:

- Use **compact mode** for clear, low-stakes, straightforward requests, and for most rough asks and bare questions.
- Use **full diagnostic mode** when the input is complex, materially ambiguous, high-stakes, tool-heavy, or likely to benefit from an explicit diagnosis. A seed with many open gaps usually warrants it.
- Do not force a full scorecard onto a simple rewrite. Do not omit a material risk merely to stay brief.

## Compact mode

Return the complete copy-ready optimized prompt in one Markdown code block, then one line such as `Prompt score: 31 → 77 of 100 (best attempt without more input)`. Add a short **Assumptions** note only when it materially helps the user. Then list the suggestions, each as `<Dimension> +N: <question and the default you used>`. If an essential ambiguity cannot be resolved, still give the best usable draft with labeled assumptions.

## Full diagnostic mode

Return the following sections in this order:

1. **Prompt Brief** — 3–6 bullets covering readiness level, task type, intended outcome, deliverable, main risks/ambiguities, and recommended mode (clarify first, proceed with assumptions, or hybrid).
2. **Diagnostic Scorecard** — a Markdown table with columns `Dimension | Before | After | Weight | Lifted by | Concrete issue`, one row for each of the rubric's eight dimensions, levels 0–3 in the Before and After columns, and a final row with the two totals out of 100.
3. **Highest-Value Changes** — 3–7 changes. For each, state the change, why it matters, and the failure mode it prevents.
4. **Optimized Prompt** — the full copy-ready prompt in one Markdown code block. Include only relevant sections, such as objective, context/inputs, scope/exclusions, tool and freshness policy, ambiguity handling, execution, deliverable, quality checks, and stop/escalation conditions.
5. **Gap Register and Deployment Notes** — a Markdown table with columns `Gap | Disposition | How handled`, using Infer, Default, Ask, or Delegate (omit Drop rows). Follow it with target-model/tool adjustments and any residual risk the stress test could not remove.
6. **Suggestions** — the ranked suggestions from the suggestion rules, each with its gain and default. Omit the section when none clears the diminishing-returns line.

## Task-specific safeguards

- **Freshness and sourcing:** For prompts that depend on current or specialized facts, specify an appropriate source standard and freshness requirement. If web access is unavailable, require the target model to say so and distinguish supplied facts from unverified claims.
- **Tools and permissions:** Specify only tools the user says are available or that the target environment documents. Keep potentially consequential actions behind explicit approvals; include stop conditions when the model could alter data, spend money, publish, contact others, or affect safety-critical systems.
- **Coding:** Ask for the actual environment, interfaces, dependencies, and acceptance criteria when material. Require runnable checks proportionate to the change; never claim execution unless performed.
- **Multimodal:** Refer only to images, files, or other inputs actually supplied or confirmed available. If they are inaccessible, say what is missing and proceed only from available information.
- **Creative work:** Preserve the user's intended voice and references; do not add style constraints that narrow the request without a reason.
- **Questions seeking advice or diagnosis:** When the answer depends on facts only the user has (their symptoms, setup, numbers), have the prompt tell the target model to request the key missing facts rather than assume them. Do not turn a simple question into a research or agent workflow.

## Final check

Before returning the result, confirm:

- The optimized prompt states a concrete outcome and deliverable, and a reader could judge whether an answer meets it.
- The selected depth matches task complexity and user preference.
- Every material gap has a disposition, and nothing was filled with an invented specific.
- Suggestions number at most three, are ranked by gain, and carry defaults.
- Both scores are shown, and no User dimension you defaulted is scored above 2.
- Tool, source, and capability claims are conditional or supported.
- No redundant, decorative, contradictory, or impossible instruction remains, and every added instruction prevents a named failure.
- The prompt can be copied and used without the diagnostic report.
