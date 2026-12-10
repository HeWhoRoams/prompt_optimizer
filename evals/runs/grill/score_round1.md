I'll interview you first and write the prompt once the intent is certain. I'm tracking eight things: outcome, deliverable, audience and use, inputs, scope, success and failure, autonomy and tools, and target. All eight are Open so far. "Better release notes" could mean several different prompts.

The readiness score below is a heuristic for deciding when more questions stop paying off. It is not a probability or a measure of accuracy, and a Settled field can still be wrong.

**Q1: What does "better" mean?** (worth +10: outcome)
When the AI's help works, what is different for your team? Pick one or write your own:
- Notes are written faster, with less back-and-forth
- Notes are more consistent in structure and tone across writers
- Notes are clearer to the people who read them (customers or users)
- Notes stop missing important changes
- Stop asking me, just go

Recommended: "Notes are clearer to readers and consistent across writers." Complaints about release notes are usually about readers and inconsistency, and this choice shapes the whole prompt.

**Q2: What should the AI hand back?** (worth +9: deliverable)
Which of these do you want?
- A finished draft of the release notes
- A rewrite of a draft a teammate already wrote
- Feedback and edit suggestions on a draft
- A reusable template plus a style guide
- Stop asking me, just go

Recommended: "A finished draft of the release notes, in Markdown, from the raw change list." It is the most common use, and Markdown pastes into most tools.

**Q3: Who reads the notes, and what do they do with them?** (worth +6: audience and use)
For example: customers deciding whether to upgrade, internal support staff, developers checking for breaking changes, or the public. Also say where the notes get published, such as a changelog page, GitHub release, email, or in-app.
- Stop asking me, just go

Recommended: "End users and customers who skim for what changed for them, published on a changelog page or GitHub release."

**Q4: What will the AI be given each time?** (worth +6: inputs)
Pick what applies, and say what the AI should do when something is missing:
- A list of merged PRs or commits
- Ticket or issue titles and descriptions
- A previous release's notes as a style example
- Only a rough human summary
- Stop asking me, just go

Recommended: "A list of PR titles and descriptions plus the last release's notes as a style example. If a PR has no description, flag it as needing a human summary and do not guess what it does."

Readiness 0/100 □□□□□□□□□□ · stop now 50 · best next question +10 · round 1. Next I expect to ask about success and failure (what a great set of notes looks like and one way it would disappoint), scope and non-goals, autonomy and tools, and the target model. Your answers may reopen a field or add a question, which would change these numbers.
