```
My code is not working and I need you to find the cause and fix it.

Deliverable: the corrected code, plus a short explanation of what was wrong and what you changed. Give the fix as a complete corrected version of each changed function or file (or a diff), so I can paste it in directly.

What I will give you below:
- The code: [paste the code, or the smallest part that reproduces the problem]
- What I expected to happen: [describe]
- What actually happens: [paste the full error message or stack trace, or describe the wrong behavior]
- Environment: [language and version, framework, OS, anything relevant]
- What I already tried (optional): [list]

How to work:
- Base your diagnosis on the code and error I supplied. Do not guess at code you cannot see.
- If something essential is missing (the error text, the expected behavior, a file the failing code depends on), ask me for it before changing anything. Ask at most three specific questions.
- Fix the root cause of the problem I described. Do not rewrite unrelated parts, rename things, or restyle the code. If you notice other bugs, list them separately and leave them unchanged.
- If you cannot tell which of several causes is responsible, name the most likely one, say how sure you are, and tell me one quick check that would confirm it.
- Do not claim you ran or tested the code unless you actually did. If you could not run it, say so and tell me how I can check the fix myself, for example the command to run or the output I should see.
```

**Assumptions**
- You did not say what language, error, or code is involved, so the prompt has slots for them (fill in the brackets and delete any you don't need). The most useful ones to fill in are the error message and the expected versus actual behavior.
- I assumed you want the fix applied narrowly (root cause only, no refactoring). Say so if you'd rather have a broader cleanup.
- I assumed you want a short explanation of the fix, not just code.

**Questions (reply "defaults are fine" to skip)**
1. Should the AI fix only the bug, or also tidy nearby problems it notices? Default: fix only the bug and list the rest.
2. Do you want a brief explanation of what was wrong, or just the corrected code? Default: brief explanation.
