# Worked examples

Three common, simple inputs and the compact-mode result the skill should produce. **These predate the scored output**: the current skill also returns a `Prompt score: before → after` line and puts a point gain next to each suggestion (see the rubric in `.agents/rubric/prompt-rubric.md`), which the examples below do not show. The optimized prompts remain valid illustrations. A real scored run is in [`observed-runs.md`](observed-runs.md). They are the single source for `evals/examples.json`; `tests/test_skill_packages.py` checks that every optimized prompt below matches that file and passes the mechanical checks (at most three questions, each with a default; required safeguards present; no invented specifics). They do not prove a model produces them: run them through the skill and compare using `evals/rubric.md`.

## Example 1: A thin ask with missing inputs

Readiness: **rough ask**. Mode: **compact**.

**Input**

```text
write me a cover letter
```

**Optimized prompt**

```text
Write a cover letter for the job I'm applying to, using only the material I provide below.

Inputs (I will paste these):
- Job posting: [paste]
- My resume or relevant experience: [paste]
- Tone, if I name one: [e.g. warmer, more formal]. If I don't, use professional and direct.

Deliverable: one ready-to-send cover letter of 250-350 words with a greeting, three short paragraphs (why this role, my strongest matching evidence, a closing call to action), and a sign-off.

Rules:
- Use only achievements, skills, and facts that appear in my resume or notes. Never invent employers, titles, numbers, or credentials.
- Mirror the posting's key requirements where my material supports them. If a requirement has no support, leave it out instead of stretching.
- If the job posting or my experience is missing, do not write a generic letter. Say what is missing and ask for it.
- After the letter, list any claim you were unsure about so I can verify it.
```

**Assumptions**

- Length defaults to 250-350 words.
- Tone defaults to professional and direct.

**Questions (ranked, each with a default)**

1. Tone: default is professional and direct. Want it warmer or more formal?
2. Length: default is 250-350 words. Need it shorter or longer?

## Example 2: A thin ask with safe defaults

Readiness: **rough ask**. Mode: **compact**.

**Input**

```text
give me a workout plan
```

**Optimized prompt**

```text
Create a weekly workout plan for me.

Use what I tell you about my goal, days per week, equipment, experience level, and any injuries or health conditions. For anything I have not said, assume: general fitness, 3 days a week, beginner, no equipment, no injuries. State each assumption you used at the top of your answer so I can correct it.

Deliverable: a table with day, focus, exercises with sets and reps, and rest, plus a short note on how to progress over the next four weeks.

Rules:
- Use only equipment I say I have.
- Match volume and intensity to my experience level. When unsure, start easier.
- Include a brief warm-up and cool-down.
- If I mention an injury or health condition, say the plan is general information and suggest a qualified professional for anything specific to it.
- Do not promise specific results.
```

**Assumptions**

- Goal: general fitness. Schedule: 3 days a week. Level: beginner.
- Equipment: none. Injuries: none.

**Questions (ranked, each with a default)**

1. What is your goal? Default is general fitness.
2. How many days a week, and what equipment? Default is 3 days and no equipment.
3. Any injuries or health conditions? Default is none.

## Example 3: A request that depends on material the model cannot see

Readiness: **rough ask**. Mode: **compact**.

**Input**

```text
my code is broken, fix it
```

**Optimized prompt**

```text
Help me find and fix a bug in my code.

I will provide: the code, the exact error message or wrong behavior, what I expected instead, and the language and version. If any of these is missing, ask for it before proposing a fix. Do not guess at code you cannot see.

Deliverable:
1. The likely cause in one or two sentences, and the evidence in the code or error that supports it.
2. The smallest change that fixes it, as a diff or the corrected snippet.
3. How I can confirm the fix: a command or test to run.

Rules:
- Do not claim you ran the code or tests unless you did. If you cannot run it, say the fix is untested.
- Change only what the bug requires. Mention other problems separately instead of rewriting them.
- If more than one cause is plausible, rank them and say what to check to tell them apart.
```

**Assumptions**

- Explanation length: short.

**Questions (ranked, each with a default)**

1. Fix only, or fix plus explanation? Default is a short explanation.

## Observed runs

See [observed-runs.md](observed-runs.md) for what the skill actually produced for these inputs, with the model alias and usage for each run.
