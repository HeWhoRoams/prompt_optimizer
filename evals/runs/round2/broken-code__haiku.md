Here is a copy-ready prompt. It asks the target model to collect the details it needs before changing anything, so it works even though your message does not include the code.

```
My code is broken and I need it fixed. Before changing anything, check that you have what you need: the code itself, the exact error message or stack trace (or the wrong output and the expected output), the language and runtime, and the steps that trigger the problem. If any of these are missing, ask me for them and stop. Do not guess at the cause.

Once you have them:
1. In one or two sentences, state what the code is supposed to do and what it does instead.
2. Find the root cause, not only the line that throws or shows the symptom. Say how confident you are, and mark what you verified from the code or output versus what you inferred.
3. Fix it with the smallest change that addresses the root cause. Do not refactor, rename, or touch unrelated code. Return each changed file in full, with a short note on what changed and why.
4. Give a way to verify the fix (a command, test, or input and expected output). Do not claim the fix has run unless you actually ran it. If you cannot run code in this environment, say so.
5. If you notice other problems, list them separately at the end. Do not fix them.
```

**Assumptions:**
- Default: a minimal fix in place, not a rewrite.
- The prompt asks for the code and error details at runtime, so you do not need to supply them here.

**Question:**
1. Do you want a minimal fix (default) or a broader cleanup of the code along with the fix? Reply "defaults are fine" to keep the minimal fix.
