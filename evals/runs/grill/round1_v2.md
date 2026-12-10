I'll grill you first and write nothing until the brief is confirmed. Round 1 of 5 questions:

**Q1: What "better" means**
What is different for your team when the release notes are good? For example: faster to write, fewer rewrites in review, customers understand changes, support gets fewer questions, or something else?
- Stop asking me, just go
Recommended: Customers can tell what changed and whether it affects them, and writers spend less time rewriting drafts. Pick the one that hurts most today if you need to rank them.

**Q2: What the AI produces**
Should the AI write release notes from scratch, edit and improve drafts your team already wrote, or review drafts and give feedback without rewriting?
- Draft from raw inputs
- Edit an existing draft
- Review and give feedback only
- Stop asking me, just go
Recommended: Draft from raw inputs, then flag anything it was unsure about. Your team keeps the final edit.

**Q3: Deliverable and where it goes**
What exactly comes out, and where does it go next? Give the format (Markdown, plain text, HTML, a changelog file), roughly how long, and where it is published (GitHub release, docs site, email, in-app).
- Stop asking me, just go
Recommended: One Markdown document grouped by change type (New, Improved, Fixed), one line per change, ready to paste into a GitHub release.

**Q4: Audience**
Who reads the finished notes, and what do they do with them? For example: end users deciding whether to upgrade, developers checking for breaking changes, internal sales and support teams.
- Stop asking me, just go
Recommended: Non-technical end users first, with breaking changes called out separately for developers.

**Q5: What the AI gets as input**
What will the AI have in front of it each time: commit messages, pull request titles, ticket descriptions, a diff, or last release's notes as a style example? And what should it do when information is missing, such as a change with no explanation: ask, skip it, or mark it for a human?
- Stop asking me, just go
Recommended: PR titles and descriptions plus the previous release's notes as a style guide. When a change is unclear, mark it "needs human input" instead of guessing.
