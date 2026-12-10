Round 1 is settled: consistent style across writers, a full Markdown draft, customers who skim to see if an update affects them, and a pasted list of merged pull request titles as input. You skipped the worst-answer question, so I'm carrying it as an assumption: the worst answer is one that invents user-facing changes the titles don't support. Tell me if that's wrong.

**Q1: The house style**
What does "consistent" mean in practice? Do you have a style guide or a past set of release notes the AI should match? If you can paste one, I'll treat it as the style source. If not, say how the notes should look: headings, grouping, tone, sentence shape.
- Stop asking me, just go
Recommended: Paste one or two past release notes you like. The AI copies their structure and tone, which is the most reliable way to get the same style from every writer.

**Q2: Titles that say nothing to a customer**
PR titles are often internal ("Refactor auth middleware", "Bump deps"). What should the AI do with those, and with a title where the customer impact is unclear?
- A) Leave out internal-only items, and mark unclear ones "[confirm impact]" instead of guessing
- B) Include everything, reworded as plainly as it can
- C) Something else
- Stop asking me, just go
Recommended: A. Customers skim for "does this affect me," so internal changes are noise, and a guessed impact is worse than a visible flag.

**Q3: Shape of the draft**
Which of these should every draft have? Pick any, or name your own.
- Version number and date at the top
- Grouped sections (for example New, Improved, Fixed)
- A one-line "who this affects" cue on each item
- Links to the pull requests
- A length cap
- Stop asking me, just go
Recommended: Version and date as placeholders, grouped sections (New, Improved, Fixed), one short plain-language line per item, no PR links (customers don't use them), and a cap of about 150 words unless there are more than 10 items.

**Q4: Where it runs and what it may do alone**
Which tool or model will you paste this into (a chat assistant, an internal tool, an API)? Can it only write text, or can it also look things up, such as the code, the tickets, or earlier release notes?
- Stop asking me, just go
Recommended: A chat assistant that can only write text. It uses only the pasted titles, and it asks nothing mid-draft: it flags gaps inside the draft and you resolve them before publishing.

Certainty ■■■■□□□□ 4 of 8 settled · 1 assumed · 3 open · round 2
Still open: scope and non-goals (Q2 and Q3), autonomy and tools (Q4), target (Q4), and the exact style rules (Q1). Your answers may reopen a field or add a question, for example if the style sample shows a structure we haven't covered.
