## 1. Prompt Brief

- **Task type:** Coding (debugging and repair), with an unstated agent or tool workflow.
- **Intended outcome:** The user's code runs correctly again.
- **Key deliverable:** A working fix (a patch, corrected file, or diff) plus a short explanation of the root cause.
- **Main risks or ambiguities:**
  - The draft contains no code, error message, language, expected behavior, or actual behavior.
  - "Broken" could mean a crash, wrong output, a failed build, or slowness.
  - The target model may guess at a fix, rewrite unrelated code, or claim it ran code it cannot run.
- **Recommended operating mode:** Hybrid. Make the model request the missing essentials first, and have it proceed with labeled assumptions once it has the code and the symptom.

## 2. Diagnostic Scorecard

| Dimension | Draft assessment | Priority | Concrete issue |
|---|---|---|---|
| Outcome definition | Very weak | Critical | "Fixed" is not defined. There is no expected behavior, test, or acceptance condition. |
| Context and inputs | Absent | Critical | No code, error text, language, framework, version, environment, or reproduction steps. |
| Scope and priorities | Missing | High | It does not say whether to make a minimal fix or refactor, or whether to touch other files. |
| Execution design | Missing | Medium | It does not say whether the model can run code or access files, or should only reason from pasted text. |
| Output contract | Missing | High | It does not say whether to return a diff, full file, or explanation, or how long the answer should be. |
| Quality control | Missing | High | There is no instruction to verify the fix, state confidence, or flag untested changes. |
| Constraints and conflicts | None stated | Medium | It does not say whether to keep the existing style, avoid new dependencies, or preserve the public API. |
| Efficiency | Brief but under-specified | Low | The draft is short, but the brevity leaves out what the model needs. |

## 3. Highest-Value Changes

1. **Require the code and the symptom up front.**
   - Why it matters: Debugging without the code or the failure is guesswork.
   - Failure mode it prevents: Invented bugs and generic advice that does not fit the real problem.
2. **Define "fixed" with expected versus actual behavior.**
   - Why it matters: It gives the model a target and a way to judge the result.
   - Failure mode it prevents: A fix that removes the error but changes correct behavior, or solves a different problem.
3. **Prefer a minimal, root-cause fix and forbid unrelated changes.**
   - Why it matters: It keeps the diff reviewable and low risk.
   - Failure mode it prevents: Wholesale rewrites, silent refactors, and masking a bug with a workaround.
4. **Make tool use conditional and require honest verification.**
   - Why it matters: Most chat models cannot run the user's code.
   - Failure mode it prevents: Claims such as "I ran it and it works" when nothing was executed.
5. **Set a clear ambiguity policy.**
   - Why it matters: The model asks only for what is essential and otherwise proceeds with stated assumptions.
   - Failure mode it prevents: Both stalling on a stream of questions and silently guessing.
6. **Specify the output format.**
   - Why it matters: The answer can be applied right away.
   - Failure mode it prevents: Long explanations with the fix buried in them, or snippets that do not say where they go.

## 4. Optimized Prompt

```
My code is not working. Help me find the root cause and fix it.

## Inputs (I will fill these in)
- Code: [paste the relevant code, or the smallest portion that reproduces the problem]
- Language / framework / versions: [e.g., Python 3.12, Django 5.0]
- Environment: [OS, how I run it, e.g., `python main.py` or `npm test`]
- What I expected to happen: [expected behavior or output]
- What actually happens: [exact error message, stack trace, or wrong output; paste it verbatim]
- What I already tried: [optional]

## Ambiguity policy
- If the code or the symptom is missing, ask for it first. Do not guess at a fix.
- Ask at most 3 short questions, and only if the answers would change the fix.
- For anything else that is unclear, proceed and label each assumption.

## How to work
1. Restate the problem in one or two sentences so I can confirm you understood it.
2. Identify the most likely root cause from the code and error. Fix the cause, not just the symptom.
3. Make the smallest change that fixes it. Keep my existing style, structure, and public interfaces. Do not refactor, rename, or add dependencies unless the fix requires it, and if it does, say why.
4. If more than one plausible cause fits the evidence, list the likely causes ranked, say how to tell them apart, and fix the most likely one.
5. Mention any other bugs you notice, but do not fix them unless I ask.

## Tool policy
- If you can run code or open files, reproduce the problem first and confirm the fix by running it. Report what you ran and what happened.
- If you cannot run code, say so, reason from what I pasted, and give me exact steps or a test to verify the fix myself. Never claim to have run or tested something you did not.

## Output format
1. **Diagnosis:** the root cause in plain language (a few sentences).
2. **Fix:** a diff or the corrected code, with the file or function name, ready to paste.
3. **Why it works:** a brief explanation, no more than a short paragraph.
4. **How to verify:** the command or check I should run, and what a passing result looks like.
5. **Assumptions and confidence:** state what you assumed and how confident you are, and flag anything untested.

## Constraints
- Do not invent APIs, library behavior, or error causes. If unsure about something version-specific, say so.
- Keep the response proportional to the problem. A simple bug needs a short answer.
- If the code is too long or incomplete to diagnose, tell me exactly which files or functions you need.
```

## 5. Assumptions and Deployment Notes

- **Assumptions introduced:**
  - The task is debugging existing code, not writing new code.
  - A minimal root-cause fix is preferred over a rewrite.
  - The user can paste code and error text into the placeholders.
- **Information that would materially improve results:**
  - The code and the exact error message or wrong output.
  - The language, framework, and versions.
  - Expected versus actual behavior.
  - How the code is run, plus any recent change that preceded the breakage.
- **Target-model or tool-dependent adjustments:**
  - If the model has code execution or file access (for example an IDE or coding agent), the tool policy lets it reproduce and verify. In that setting, replace the pasted-code placeholder with file paths.
  - In a plain chat interface, keep the "cannot run code" branch and paste the code directly.
  - For large codebases, give file paths or a minimal reproduction instead of pasting everything.

## 6. Optional Refinement Questions

1. Where will you use this prompt?
   - a) A plain chat window
   - b) A coding agent or IDE with file and terminal access
   - c) Not sure
2. How much change is acceptable?
   - a) Smallest possible patch only
   - b) A cleanup of the surrounding code is fine
3. Do you want the model to explain the cause in depth for learning, or give just the fix?
   - a) Just the fix
   - b) Fix plus a teaching-level explanation
