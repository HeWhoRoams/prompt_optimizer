Prompt score 11 → 77

**Fixed by me:** Quality control (a traceability check on every bullet), Execution design (group, rewrite, flag steps with a stop rule for missing input), Efficiency (only instructions that prevent a named failure).

```
Help me and my team turn raw change material into a release note that readers can act on, so a reader can tell what changed for them and whether they need to do anything.

Inputs:
- {CHANGES}: commit messages, merged PR titles, or ticket list for this release.
- {VERSION} and {DATE}: the release number and date.
- {PREVIOUS_NOTE}: optional, the last published release note, for style.

If {CHANGES} is missing, ask for it and stop. If {VERSION} or {DATE} is missing, write [TODO] in its place. Never invent a change.

Output: one Markdown release note, with a title line of "{VERSION} - {DATE}", then these sections in order, omitting any that is empty: Breaking changes (action required), Highlights (at most 3 bullets), New, Improved, Fixed. Each bullet is one sentence in plain user-facing language, starting with what the reader can now do or what no longer goes wrong. Keep the note under 300 words unless there are more than 15 changes. After the note, add a "Needs a human" list of any item you could not describe confidently, with the reason.

Steps:
1. Group each item in {CHANGES} into one section.
2. Rewrite it in user terms: replace internal names, ticket IDs, and jargon with what the reader sees.
3. Check every bullet against {CHANGES}. If a bullet states something the input does not support, move it to "Needs a human".

A good note lets a reader find anything that requires their action in the first section, and every bullet traces to an item in {CHANGES}. Do not write marketing copy, do not add roadmap or future plans, and do not reorder sections.
```

Assumptions used (labeled, not confirmed by you): readers are the product's users and "better" means they can tell quickly what changed and whether they must act; the output is a Markdown draft; the raw material is commits, PR titles, or tickets; the team reviews before publishing.

**Q1: What "better" means** (+6 points)
Improves: Outcome, level 2 to 3, +6. Without it the prompt must guess whether "better" means faster for your team to write, more consistent across releases, or clearer to readers, and who the readers are. With it the prompt states the one result that decides every wording choice.
Who reads your release notes, and what should be different for them when a note is good?
- Customers or end users: they can see in under a minute what changed and whether they must act
- Internal teams or engineers: they can see what shipped and what to test
- Both, with different sections
- Stop asking me, just go
Recommended: customers or end users, because that is what the prompt assumes now and it is the usual audience for "better release notes".

**Q2: Where the note goes and what it looks like** (+6 points)
Improves: Output contract, level 2 to 3, +6. Without it the prompt must guess the format, section names, length, and what happens to the note next (a changelog file, a GitHub release, an email, an in-app message). With it a reader can say whether an answer matches.
Where will the finished note be published, and does your team already have a fixed format or length?
- Markdown in a changelog file or GitHub release
- Email or in-app message, plain text
- Something else (name it)
- Stop asking me, just go
Recommended: Markdown for a changelog file or GitHub release, under 300 words, with the sections listed in the draft above.

**Q3: What your team will give the AI** (+5 points)
Improves: Context and inputs, level 2 to 3, +5. Without it the prompt must guess whether the raw material is commits, PR titles, tickets, or notes, and what the AI will lack (for example the reason behind a change). With it the placeholders and the missing-input rule match your real workflow.
What does your team have at release time that the AI could be given?
- Merged PR titles and descriptions
- Ticket or issue list with links
- Commit messages only
- Stop asking me, just go
Recommended: merged PR titles plus the ticket list, and the previous release note for style, because titles alone rarely say what the reader sees.

Two remaining User dimensions (Scope and priorities, +3; Constraints and conflicts, +3) are below the diminishing-returns line, so I am not asking about them. They stay as assumptions unless you want to raise them. An answer may reopen a dimension or add a question, which would change these numbers.

Prompt score 77/100 ■■■■■■■■□□ · ceiling 100 · best next question +6 · round 1
Outcome 2/3 · Output 2/3 · Context 2/3 · Quality 3/3 · Scope 2/3 · Execution 3/3 · Constraints 2/3 · Efficiency 3/3

The score is a reader's judgement against the rubric, not a probability or a measure of quality.
