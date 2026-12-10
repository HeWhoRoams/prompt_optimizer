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
