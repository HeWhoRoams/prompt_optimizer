## 1. Prompt Brief

- **Task type:** Hybrid. Debugging and code repair, with a possible explanation deliverable.
- **Intended outcome:** The user's code runs correctly again. The draft does not say what "broken" means, so the outcome is not yet assessable.
- **Key deliverable:** A diagnosis of the failure, a minimal fix applied to the code, and a verification that the failure no longer occurs.
- **Main risks or ambiguities:** No code, language, framework, error message, expected behavior, or file location is supplied. The model may guess a project, rewrite working code, or "fix" something other than the user's actual problem. "Fix it" also does not say whether the model may edit files.
- **Recommended operating mode:** Hybrid. Ask for the essential missing inputs first. If the code is already available in the workspace, locate and reproduce the failure before asking further.

## 2. Diagnostic Scorecard

| Dimension | Draft assessment | Priority | Concrete issue |
|---|---|---|---|
| Outcome definition | Not assessable | Critical | "Broken" is undefined. The draft does not say what happens, what should happen, or how the user will know it is fixed. |
| Context and inputs | Missing | Critical | No code, file paths, language, framework, runtime, error text, stack trace, or reproduction steps are given. |
| Scope and priorities | Undefined | High | No boundary between a minimal fix and a refactor. No statement of which files may change or what must not change. |
| Execution design | Absent | High | No guidance on whether to diagnose first, ask first, or edit directly. No rule on running tests or commands. |
| Output contract | Absent | Medium | No format for the result. The user may want a one-line fix, a diff, an explanation, or all three. |
| Quality control | Absent | High | No validation step. Nothing says how to confirm the fix works or how to report what could not be verified. |
| Constraints and conflicts | None stated | Medium | No constraints on language, style, dependencies, or whether commits are allowed. Nothing conflicts, but nothing is bounded. |
| Efficiency | Very short | Low | The draft is concise, but its brevity is the problem. The missing information would cost more to recover later than it costs to ask for now. |

## 3. Highest-Value Changes

1. **Require the error and the expected behavior.**
   - Why it matters: The fix depends on the symptom. Without the error text, the model is guessing.
   - Failure mode it prevents: Fixing an imagined bug while the real one stays in place.
2. **Require the code or its location, and the language and runtime.**
   - Why it matters: Without these, the model cannot read the code or choose valid APIs and commands.
   - Failure mode it prevents: Hallucinated files, functions, or library behavior.
3. **Define the reproduction step.**
   - Why it matters: A fix is only verified if the failure can be triggered before and after the change.
   - Failure mode it prevents: Declaring success without evidence.
4. **Set the edit boundary: minimal fix, no refactoring, no unrelated changes.**
   - Why it matters: Broad rewrites introduce new bugs and make the diff hard to review.
   - Failure mode it prevents: Overreach, including changes to files the user did not mention.
5. **State the tool policy conditionally.**
   - Why it matters: The model may not have file access, a shell, or the ability to run tests.
   - Failure mode it prevents: Claiming to have run code or read files it could not access.
6. **Define the ambiguity behavior and the stop condition.**
   - Why it matters: The model needs to know when to ask, when to proceed with labeled assumptions, and when to stop.
   - Failure mode it prevents: Silent guessing, or an endless loop of attempts on an unclear problem.
7. **Specify the output: root cause, diff, verification, and what remains unverified.**
   - Why it matters: The user can then review and trust the result without rereading the whole codebase.
   - Failure mode it prevents: A vague "fixed it" with no way to check.

## 4. Optimized Prompt

```text
Objective
Diagnose and fix the bug in my code described below. Success means the reported failure no longer occurs and the change is minimal, reviewable, and verified as far as the available tools allow.

Context and supplied inputs
- What I am running: [language, framework, version, runtime or OS]
- Code: [paste the relevant code, or give exact file paths if the code is in the workspace]
- Observed behavior: [exact error message, stack trace, or wrong output, verbatim]
- Expected behavior: [what should happen instead]
- Steps to reproduce: [the shortest sequence that triggers the problem]
- Recent changes, if known: [what changed just before it broke]
Use only the material above. Do not assume the surrounding project, its conventions, or its dependencies.

Scope, priorities, and exclusions
- Required: identify the root cause of the reported behavior and fix it.
- Keep the change minimal. Do not refactor, rename, reformat, or restructure code unrelated to the bug.
- Do not add dependencies or new features.
- If the bug has a symptom in several places, fix the shared cause, not each symptom separately.

Tool and access policy
- If you can read the workspace files, read the relevant files before proposing any change. Do not guess their contents.
- If you can run code or tests, reproduce the failure first, then re-run after the fix.
- If you cannot read files or run code, say so explicitly. Reason from the supplied code only, and label every conclusion that you could not verify by running it.
- Do not claim that any test, command, or reproduction passed unless you actually ran it.

Ambiguity and assumption policy
- If the error, expected behavior, or code needed to diagnose the problem is missing, ask for it before editing anything. Ask at most three questions.
- If the cause is clear from the supplied material, proceed. Label each assumption you make.
- If two plausible causes remain after reading the code, state both, explain what distinguishes them, and ask which to test before changing code.

Execution instructions
1. Restate the failure in one sentence to confirm your understanding.
2. Identify the root cause and explain it briefly, citing the specific lines or statements involved.
3. Apply the smallest change that fixes the root cause.
4. Verify the fix by reproducing the original steps, or by tracing the code path if you cannot run it.
5. Check the change for side effects on the paths that call the same code.

Deliverable specification
Return:
- Root cause: two to four sentences.
- Fix: the changed code as a unified diff or as the full corrected function, with the file path if known.
- Verification: what you ran or traced, and the result.
- Not verified: anything you could not test, and why.
- Assumptions: any inference you made without evidence.
Keep prose short. Do not narrate your process.

Quality checks
- The fix addresses the stated root cause, not only the visible symptom.
- The diff contains no unrelated edits.
- Every claim about behavior is either verified or labeled as inferred.

Constraints and stop or escalation conditions
- Stop and ask before any change that deletes data, alters a public interface, changes persisted formats, or touches files outside the code you were given.
- Stop and ask if the fix requires a decision about behavior that the expected-behavior description does not settle.
- Do not commit, push, or publish anything unless I explicitly ask.
```

## 5. Assumptions and Deployment Notes

**Assumptions introduced during optimization**
- The user's code is in a general-purpose language and can be read from text or from the workspace. The draft names no project, so the brief does not assume one.
- "Fix it" includes editing the code. If the user wants only an explanation, the brief should be changed to say so.
- The brief treats the request as a single bug, not a feature or a full review.

**Information that should be supplied for materially better results**
- The exact error message or stack trace, copied verbatim.
- The code, or the file paths if the model can read the workspace.
- The language, framework, and version.
- What the program should do instead, and the steps that trigger the failure.
- What changed just before the failure started.

**Target-model or tool-dependent instructions that need adjustment**
- If the target model has file or shell access, keep the tool policy. If it does not, the brief already tells it to say so.
- If the target runs in a sandbox that cannot execute code, the verification step should be limited to tracing.

## 6. Optional Refinement Questions

1. Which best describes the problem?
   - a) The program crashes or throws an error
   - b) The program runs but gives wrong output
   - c) The program hangs or runs too slowly
   - d) Something else (describe it)
2. Should I apply the fix to the code, or only explain it and suggest the change?
   - a) Apply the fix
   - b) Explain and suggest only
3. Can you share the code and the exact error text now, or do you want me to ask for them first?
   - a) Here is the code and error
   - b) Ask me first, I will paste them next
