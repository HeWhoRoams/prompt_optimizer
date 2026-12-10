```
My code isn't working and I need you to find the cause and fix it.

Before you change anything, check whether I've given you the following. If any of it is missing, ask me for it and stop. Don't guess at code you can't see.
- The code (the failing file or function is enough)
- What it should do
- What it does instead, including the full error message or wrong output
- The language and version, and the environment (framework, OS) if relevant

Once you have that:
1. Say what is causing the bug and why, in one or two sentences.
2. Give the corrected code. Change only what the fix requires. Keep my structure, naming, and style.
3. List each change in a line or two, so I can follow what you did.
4. If there are several plausible causes and the information I gave doesn't settle it, name the most likely one, say what would confirm it, and mention the runner-up.

Don't claim you ran the code or the tests unless you actually did. If you haven't, tell me how to check the fix myself (a command or a quick test).

If you notice other bugs or problems that aren't part of this issue, mention them briefly at the end and leave them unfixed unless I ask.
```

**Assumptions**
- I made this a reusable prompt with the missing details left for you to attach. I didn't invent a language, error, or goal.
- I assumed you want a minimal fix, not a refactor. Say so if you'd like a broader cleanup.

**Questions (reply "defaults are fine" to skip)**
1. What language and environment is this? Default: the prompt asks the model to request it if it can't tell from the code.
2. What is the exact error or wrong behavior? Default: the prompt asks for it if missing. Pasting the full error text works best.
3. Do you want only the fix, or a fix plus an explanation? Default: fix plus a short explanation.
