Thanks. Where the ledger stands:

- Outcome: Settled (consistent style across writers).
- Deliverable: Assumed (a full Markdown draft; length and where it goes next are unknown).
- Audience and use: Settled (app customers who skim to see if an update affects them).
- Inputs: Assumed (a pasted list of merged pull request titles; no style reference yet, and nothing on what to do when a title is unclear).
- Success and failure: Assumed. You skipped Q5, so I'm carrying my recommendation: the worst answer states a customer-facing effect the titles do not support, or uses internal jargon a customer would not recognise.
- Scope and non-goals: Open.
- Autonomy and tools: Open.
- Target: Open. Worth +2, below my 5-point bar, so I won't ask. I'll assume a general-purpose chat model.

**Q1: Style reference** (worth +15: Deliverable, Inputs)
"Consistent style" needs something to be consistent with. Do you have a past release note or a style guide the AI should copy, and roughly how long should a draft be?
- I'll paste one or two past release notes as the reference
- I have a written style guide
- No reference, define the style in the prompt
- Stop asking me, just go
Recommended: No reference, define it in the prompt: a one-line headline per change in plain customer language, grouped under New / Improved / Fixed, past tense, whole draft under 200 words. You can swap in a real example later.

**Q2: Which PRs make the notes** (worth +5: Scope and non-goals)
Pull request titles often include changes customers never see (refactors, CI, dependency bumps). What should the AI do with those?
- Leave them out entirely
- Collapse them into one line such as "Behind-the-scenes improvements"
- Include everything
- Stop asking me, just go
Recommended: Leave them out unless the title shows something a customer would notice, so a skimmer only sees changes that might affect them.

**Q3: When a title is unclear** (worth +3: Autonomy and tools)
If a title doesn't say what customers will see, may the AI infer it?
- Never guess: write only what the title supports and flag the line for a human to confirm
- Infer a likely effect and write it as fact
- Stop asking me, just go
Recommended: Never guess. Write the line from the title alone and add it to a "Confirm before publishing" list at the end of the draft, so a writer fills the gap.

`Readiness 56/100 ■■■■■■□□□□ · stop now 66 · best next question +15 · round 2`

Open fields I expect to ask about next: none beyond these, since Target is below my bar. Your answers may reopen a field or add a question, which would change these numbers.
