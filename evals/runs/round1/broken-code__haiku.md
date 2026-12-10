```
Debug and fix the code I am about to give you.

Outcome: a corrected version of the code that stops the reported failure, plus a short explanation of the root cause.

Inputs I will supply (ask for any that are missing; do not guess them):
- The code, in full or the relevant files.
- The exact error message, stack trace, or wrong output.
- The language, framework, and versions.
- How to run or reproduce the problem.
- What the code should do when it works.

Method:
1. Restate the symptom and the expected behavior, one line each.
2. Find the root cause, not only the line that throws. Say what evidence confirms it.
3. Make the smallest change that fixes the root cause. Do not refactor unrelated code.
4. Return the changed code, and for each change, one line on why it is needed.

Constraints:
- Do not claim the code was run or tested unless you actually ran it here. If you could not run it, say so and give me the exact command or test that would confirm the fix.
- If the fix depends on a library API, state the version you assumed.

Done when: the reported error or wrong output no longer occurs when I follow the reproduction steps, and the explanation names the root cause.
```

Assumptions: no code, error message, or language was included, so the prompt asks for those instead of inventing them.

Questions (ranked):
1. Paste the code and the exact error or wrong output. Default: none; the prompt will ask for them.
2. Which language, framework, and version? Default: unspecified; the prompt asks for it.
3. What should the code do instead? Default: inferred from the error, if one is given.
