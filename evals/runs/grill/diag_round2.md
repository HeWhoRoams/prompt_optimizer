Thanks, that settles the outcome and the audience. Here is what I have so far:

- Outcome: the notes read the same whoever writes them. **Settled.**
- Audience: customers who skim to see whether an update affects them. **Settled.**
- Deliverable: a full Markdown draft. Format is settled, but length, sections and where it gets posted are not. **Assumed.**
- Inputs: a pasted list of merged pull request titles. Titles are terse and often internal, and I don't yet know what to do when one is unclear. **Assumed.**

Round 2 has four questions.

**Q1: What "consistent style" means** (worth +9 over stopping)
Improves: Success and failure, Open to Settled, +9. Without it the prompt must guess what "consistent" means: a fixed structure, a fixed tone, or fixed word choices. With it the prompt can point at a concrete standard, and the rubric can check a draft against it.
How is the house style defined today?
- A. I will paste 1-2 past release notes that show it
- B. I will describe the rules (tone, headings, tense, wording) in my own words
- C. There is no written style yet. Pick a sensible one and I will correct it
- Stop asking me, just go
Recommended: B or A. Paste one past note you like and name the three rules it follows. An example plus rules pins down style better than either alone.

**Q2: Shape of the draft** (worth +9 over stopping)
Improves: Deliverable, Assumed to Settled, +9. Without it the prompt must guess the length, the sections and where the notes get posted. With it the prompt can fix the layout, and the rubric can check it.
What should the draft look like?
- A. Short: a one-line summary, then grouped bullets (New, Improved, Fixed)
- B. A flat bullet list, no groups
- C. A short intro paragraph, then grouped bullets
- Stop asking me, just go
Recommended: A. Skimmers find "does this affect me" fastest in grouped bullets, and a fixed layout is easy to keep the same across writers. Also tell me where the notes go (app store listing, in-app, website), because that sets the length limit.

**Q3: Titles that are unclear or internal** (worth +11 over stopping)
Improves: Inputs, Assumed to Settled, +6. Without it the prompt must guess what to do with a title like "refactor auth module" or "bump deps", which customers do not care about and which does not say what changed for them.
Improves: Scope and non-goals, Open to Settled, +5. Without it the prompt must guess whether internal changes are left out, merged into one line, or listed.
What should the AI do with titles that are internal, vague or missing user impact?
- A. Leave out purely internal changes, and flag vague titles to me in a list at the end instead of guessing
- B. Leave out internal changes, and write vague titles up as best it can
- C. Include everything
- Stop asking me, just go
Recommended: A. The AI sees only titles, so it cannot know the real user impact. Flagging is safer than writing something that may be wrong in front of customers.

**Q4: Freedom and target** (worth +5 over stopping)
Improves: Autonomy and tools, Open to Settled, +3. Without it the prompt must guess whether the AI may invent details or must ask first.
Improves: Target, Open to Settled, +2. Without it the prompt must guess which model or chat tool it runs in.
Which model or tool will run it? May it add detail the titles do not contain, such as a feature name or a benefit?
- A. No added facts at all. It may only reword what the titles say
- B. It may add small framing words but no new claims
- C. It may add detail, and I will check it
- Stop asking me, just go
Recommended: A, and name the tool (for example "Claude in a chat window"). Customer-facing notes that claim something false cost more than notes that are a little plain.

Readiness 47/100 ■■■■■□□□□□ · stop now 66 · best next question +11 · round 2
Outcome ● 20/20 · Deliverable ◐ 9/18 · Audience ● 12/12 · Inputs ◐ 6/12 · Scope ○ 0/10 · Success ○ 0/18 · Autonomy ○ 0/6 · Target ○ 0/4

If you answer all four, I expect a third round on only the leftovers: which breakages count as a failure (for example the AI naming a feature the PR never touched), and approval rules. Your answers may reopen a field or add a question, which would change these numbers. After round 3 I will offer to stop and go with my recommendations.
