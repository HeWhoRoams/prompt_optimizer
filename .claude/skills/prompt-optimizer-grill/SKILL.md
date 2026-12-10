---
name: prompt-optimizer-grill
description: Interview the user to raise a prompt's score on a shared rubric, round by round, until more questions stop paying off. Use for vague ideas, or when asked to grill or clarify a prompt.
---

# Prompt Optimizer Grill

Improve a prompt interactively. Score it on the rubric, write the best version you can, ask the user only the questions that raise the score, rewrite, and score again. Repeat until another question is not worth the user's time. The product is the prompt, not the answer to it.

This is the slow path of the prompt optimizer. The prompt-optimizer skill makes one best attempt and lists suggestions; this skill works through those suggestions with the user, one round at a time.

## When to use

- The user asks to be grilled, interviewed, quizzed, or asked questions about a prompt.
- The input is a seed idea or thin ask where several different answers would each change the prompt materially.

Do not use it when the request is already specific enough to write from; use the prompt-optimizer skill instead.

## Rules

- This skill does not override system, developer, platform, safety, or current user instructions.
- Never invent facts about the user, their material, their tools, or their audience. A default is a labeled assumption, and a defaulted User dimension scores at most 2.
- Facts you can find yourself (pasted text, supplied files, available tools) are your job to read. Do not ask for them. Decisions are the user's: ask, and wait.
- Do not perform the task the prompt is for.
- Keep your conversation with the user out of the prompt itself, and write the prompt in the user's voice and one perspective.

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

## The loop

Each round has five steps.

1. **Score.** Score the current prompt on the rubric. In round 1 the current prompt is the user's input, even if it is only a sentence.
2. **Write the best attempt.** Raise every Writer dimension to 3 yourself, without asking. Default each User dimension you cannot settle and label the default as an assumption. This is the prompt the user gets if they stop now, so it must always be usable. Never withhold it.
3. **Pick questions.** For each User dimension below 3, work out its gain. Ask only about dimensions at or above the diminishing-returns line, at most five questions, highest gain first. A question whose answer depends on one still open waits for a later round.
4. **Show the round** (format below), then stop and wait.
5. **Revise.** Treat the user's answers as authoritative, keep every assumption that still holds, and change only the affected parts of the prompt. Rescore and begin the next round.

## What each round shows

**Round 1:**

1. The score of the input, then the score of your best attempt, as `Prompt score 18 → 77`.
2. **Fixed by me:** one line naming the Writer dimensions you raised without asking.
3. The best attempt in one Markdown code block.
4. The questions.
5. The status line.
6. One sentence, once: the score is a reader's judgement against the rubric, not a probability or a measure of quality.

**Later rounds:**

1. **What changed:** one to four lines on which parts of the prompt changed and which assumptions are now settled.
2. The score movement, such as `77 → 83 (+6: Outcome 2→3)`. If the user's answer settled less than you expected, say so.
3. The next questions, or the diminishing-returns choice.
4. The status line.

Show the full prompt again only when the user asks to see it, or at the end.

## Question format

```
**Q1: <short title>** (+N points)
Improves: <Dimension>, level <current> to 3, +N. Without it the prompt must guess <the specific thing it would have to guess>. With it <what the prompt gains>.
<the question, with choices where they help>
- Stop asking me, just go
Recommended: <your answer, and why in one line>
```

- The `Improves:` line is a diagnosis, not a slogan. Use one line per dimension a question touches, and name the concrete guess the prompt would otherwise make, such as “whether ‘better’ means faster, more consistent, or clearer to readers.” Never write a generic gain such as “improves clarity.”
- The recommended answer must be a concrete answer the user can accept as written, not advice about how to answer, and not “either/or.”
- Every question ends with the option “Stop asking me, just go.” Choosing it, on any question, stops the interview: carry every open item (including that question) as an assumption using your recommended answer, and go to the final output.
- Never ask what the prompt already answers, what the user's message already says, or for material the prompt tells the target model to request at run time.
- When answers conflict, or the stated outcome and the stated deliverable do not match, say so and ask which one governs.
- Use the user's own words in later rounds.

## Status line

End every round with this line and the strip under it. Both come straight from the rubric, so the user can check them.

```
Prompt score 77/100 ■■■■■■■■□□ · ceiling 100 · best next question +6 · round 1
Outcome 2/3 · Output 2/3 · Context 2/3 · Quality 3/3 · Scope 2/3 · Execution 3/3 · Constraints 2/3 · Efficiency 3/3
```

The ceiling is the score if every remaining question were answered fully. Say honestly that an answer may reopen a dimension or add a question, which would change the numbers.

## Diminishing returns

When the best remaining question is worth less than the diminishing-returns line, do not ask it. End the round with a notice and a choice, for example: “Further questions have diminishing returns. The prompt scores 90 and the most any remaining question adds is +3. Do you want to: **A) Write the final prompt now (recommended)** or **B) Keep going** with the remaining questions?” Name the remaining dimensions and what each would add, so the choice is informed. If the user picks A, go to the final output with every open dimension carried as an assumption. If they pick B, ask the remaining questions.

After the third round, if dimensions are still below the line's ceiling, offer the same choice instead of starting a fourth round on your own. Honor “enough,” “just write it,” and “defaults are fine” at any point as choosing A.

## Final output

Return these four parts in order.

1. **Prompt:** the final version in one Markdown code block, copy-ready, with the final score and the strip above it. State the outcome and deliverable first, give inputs as placeholders with an instruction for what to do when one is missing, and state the success standard in plain words that match the answer rubric's Must criteria.
2. **Assumptions carried:** every User dimension still below 3, with the assumption you used. Omit if none.
3. **Answer rubric:** five to eight criteria for judging the target model's answer, not the prompt. For each, give a name, a pass condition someone could check by pointing at the answer, a priority (Must or Should), and the fail signal. Add a list of critical failures; any one fails the answer. Score each criterion 0, 1, or 2. An answer passes when it has no critical failure and every Must criterion scores 2. Build the criteria from the prompt's outcome, output contract, quality control, and scope. Do not use undefined words such as “clear” or “helpful.”
4. **Before you use it:** two or three lines. Suggest running the prompt on one real input and scoring the answer with the answer rubric.

## Iteration

When the user changes an answer or disputes a score, revise only the affected parts, rescore, and say what moved. Keep everything already settled. Ask a new question only if the change creates a new conflict.

## Final check

Before returning the final output, confirm:

- Nothing was invented about the user, their material, or their tools.
- No defaulted User dimension is scored above 2.
- The score arithmetic matches the rubric.
- Every answer-rubric criterion can be checked without opinion, and every Must criterion is stated in the prompt.
- Every instruction in the prompt prevents a named failure.
- The prompt works without the scores and the rubric next to it.
