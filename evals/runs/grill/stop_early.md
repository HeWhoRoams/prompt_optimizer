Understood, stopping the questions here. Only Q1 is settled: the readers are customers, not engineers. Everything else is marked Assumed below, so correct any row you disagree with and I will revise only that part.

## 1. Confirmed brief

| Field | Decision | Status |
|---|---|---|
| Outcome | A customer reads the note and knows what changed for them and whether they need to do anything | Assumed |
| Deliverable | A short release note in Markdown: a one-line summary, then changes grouped under headings, each change one or two sentences | Assumed |
| Audience and use | Customers, not engineers. They skim it to decide whether the update affects them | Settled (audience), Assumed (use) |
| Inputs | Raw material from the team, such as a commit log, ticket list, or change list, pasted in. The model has nothing else about the product | Assumed |
| Scope and non-goals | Required: plain-language descriptions of customer-visible changes. Avoid: internal jargon, ticket or commit IDs, file or module names, marketing hype, and any feature or benefit not in the input | Assumed |
| Success and failure | Good: a customer can say what changed and what to do. Disappointing: a rewritten commit log full of engineering terms | Assumed |
| Autonomy and tools | Draft only. No tools. The model does not publish, and it flags unclear items instead of guessing | Assumed |
| Target | Any general-purpose chat model | Assumed |

## 2. Rubric

Score each criterion 0, 1, or 2. An answer passes when it has no critical failure and every Must criterion scores 2.

| Criterion | Pass condition | Priority | Fail signal |
|---|---|---|---|
| Customer language | No internal jargon, ticket or commit IDs, or file and module names appear anywhere in the note | Must | Any such term appears |
| Customer impact | Every change line says what is different for the customer, not what the team did internally | Must | A line describes code or process work (for example "refactored the auth module") |
| Faithfulness | Every change in the note maps to an item in the input, and nothing is added | Must | A feature, benefit, or date appears that is not in the input |
| Action stated | If the input implies the customer must do something, the note says so in its own line. If not, it says no action is needed | Must | The action is missing or buried |
| Unclear items flagged | Input items that cannot be explained for customers are listed separately as questions for the team | Must | An unclear item is guessed at or silently dropped |
| Format and length | One-line summary first, then grouped changes, each one or two sentences | Should | No summary, ungrouped, or a change runs past two sentences |
| Tone | No hype words such as "amazing" or "exciting", and no apologies unless the input reports an outage | Should | Hype or filler appears |

Critical failures, any one of which fails the answer:
- It invents a feature, fix, or benefit that is not in the input.
- It includes an internal ID, a file name, or a code-level term.
- It tells customers to do something the input does not support.

## 3. Prompt

```
I need a customer-facing release note drafted from the change list below.

The readers are customers, not engineers. They will skim the note to decide whether this update affects them and whether they need to do anything. The note is done when a customer can say what changed for them and what, if anything, they must do.

Input:
[PASTE CHANGE LIST HERE: commit log, tickets, or notes]

If the change list is empty, or you cannot tell what the product is, ask me for what is missing before you write anything.

Write the note in Markdown:
- Open with a one-line summary of the release.
- Group the changes under short headings.
- Give each change one or two sentences that say what is different for the customer, not what the team did.
- If the customer must do something, state it in its own line. If not, say that no action is needed.

Rules:
- Use only what is in the input. Do not add features, benefits, or dates.
- Leave out ticket or commit IDs, file or module names, and any internal terms.
- Keep the tone plain and factual. No hype words and no apologies, unless the input reports an outage.
- If an item is too unclear to explain to a customer, do not guess. List it at the end under "Questions for the team".

You only draft the note. Do not publish or send it.
```

## 4. Before you use it

Run the prompt on one real change list and score the result with the rubric above.

Still Assumed, so check them against your team's habits: the output format and length, that readers use the note to decide whether the update affects them, that the input is a pasted change list, and that the target model is a general chat model.
