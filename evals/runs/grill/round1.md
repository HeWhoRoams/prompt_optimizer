Before I write anything, I need to pin down a few decisions. Nothing is settled yet, so I'm starting with the ones that shape everything else. Answer what you can, or reply "defaults are fine" and I'll go with my recommendations and mark them as assumptions.

**Q1: What does "better" mean?**
When a release note comes out well, what is different for your team or readers? For example: faster to write, more consistent across writers, clearer to customers, fewer support questions, or fewer rewrites in review. Please pick the one or two that matter most.
Recommended: faster to write and consistent in style across the team, because "help my team" suggests a drafting and quality workflow rather than one-off polish.

**Q2: What should the AI hand back?**
Choose one:
- (a) A full draft release note written from raw material.
- (b) An edited and improved version of a note a person already wrote.
- (c) Review feedback and suggestions on a draft, without rewriting it.
- (d) A reusable template or style guide for the team.
Also tell me the format (Markdown, HTML, in-app text, changelog file) and the usual length.
Recommended: (a) with (b) as a fallback, in Markdown, because most teams want one tool that does both and Markdown pastes almost anywhere.

**Q3: Who reads the notes, and what do they do with them?**
For example: end customers deciding whether to upgrade, internal staff such as sales and support, developers reading a public changelog, or a mix. What should they be able to do after reading, such as spot breaking changes, find a new feature, or know what to tell customers?
Recommended: pick one primary audience. A mixed audience leads to notes that serve nobody well.

**Q4: What will the AI be given each time?**
Examples: a list of merged pull requests, commit messages, tickets or issues, a product manager's rough bullets, a diff, or last release's notes as a style sample. Also tell me what it will usually lack, such as customer impact or screenshots. If something is missing, should it ask, leave a visible placeholder, or leave it out?
Recommended: have it leave a visible `[NEEDS INFO: ...]` placeholder rather than guess, because invented details in release notes are the costliest mistake.

**Q5: What is the worst thing an answer could do?**
Name at least one concrete way a release note from this AI would disappoint you. For example: invented features, internal jargon or ticket IDs leaking out, a marketing tone, missing breaking changes, burying the important change, or wrong version numbers.
Recommended: treat "mentions something that did not ship" and "omits a breaking change" as automatic failures, because both hurt readers directly.

I'll hold off on autonomy, tools, and target model until I hear these. They depend on your answers, and I don't want to guess.
