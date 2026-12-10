# Observed runs

What the skill actually produced when the three inputs in [examples.md](examples.md) were run through it, before and after one round of tightening, and against a baseline run of the previous `prompt_optimizer.md`. The hand-written examples show the target; these are real outputs. Raw outputs and metrics are in [`evals/runs/`](../evals/runs/) (`round1/`, `round2/`, `baseline/`).

> **Note:** everything below, except the final section "Shared rubric", was run before the skills were rebuilt around the shared prompt rubric. The scores and question formats in those runs belong to the earlier design (the grill then scored an eight-field intent ledger). They are kept as history, not as a description of the current skills.

## How these were run

- **Date:** 2026-12-09, both rounds.
- **Skill:** `.agents/skills/prompt-optimizer/SKILL.md`, given to each run as the only file it could read. Round 1 used the version before tightening, round 2 the version after.
- **Runner:** one fresh Claude Code subagent per run, started with no other context. Each read `SKILL.md`, answered the user message `Make this a better prompt: <input>`, and wrote its answer to a file.
- **Models:** requested by alias, `sonnet` and `haiku`. The harness did not report exact model IDs or context-window sizes, so neither is recorded here.
- **Usage reported by the harness:** subagent tokens per run (includes harness overhead, not just the skill) and tool calls. The expected count is 2 (read the skill, write the answer). Three of twelve runs used 3; the transcripts were empty, so I could not check what the extra call was.
- **Scoring:** mechanical checks plus one reviewer's counts and notes. The reviewer is the same session that wrote the skill, and the review was not blind.

## What changed between rounds

Round 1 showed one recurring weakness and three one-off slips. `SKILL.md` was changed as follows:

- **Question rules:** ask only about choices the optimizer made for the user, or facts the prompt cannot collect itself. Never ask for an input the prompt already tells the target model to request or that the user will paste in. A default must be a concrete value, not "none". Zero questions is allowed.
- **Writing the prompt:** use the user's own voice and one perspective, and keep the optimizer's conversation with the user ("defaults are fine") out of the prompt.
- **Readiness definitions:** a seed has no named deliverable ("help me with fitness"); a rough ask names one ("a workout plan"). Round 1 labeled the workout input a seed in one run and a rough ask in another because the definitions did not settle it. The example was also mislabeled; it is now "rough ask".

## Results

| Input | Model | Round | Prompt words | Questions | Redundant questions | Tokens | Tool calls |
|---|---|---|---|---|---|---|---|
| cover letter | sonnet | 1 | 280 | 3 | 2 | 82,001 | 2 |
| cover letter | sonnet | 2 | 225 | 3 | 1 | 82,155 | 2 |
| cover letter | haiku | 1 | 180 | 3 | 2 | 99,615 | 3 |
| cover letter | haiku | 2 | 248 | 1 | 0 | 83,994 | 2 |
| workout plan | sonnet | 1 | 257 | 3 | 3 | 82,116 | 2 |
| workout plan | sonnet | 2 | 321 | 3 | 3 | 82,377 | 2 |
| workout plan | haiku | 1 | 277 | 3 | 3 | 99,716 | 3 |
| workout plan | haiku | 2 | 267 | 3 | 0 | 84,411 | 2 |
| broken code | sonnet | 1 | 221 | 3 | 2 | 81,878 | 2 |
| broken code | sonnet | 2 | 278 | 2 | 0 | 82,218 | 2 |
| broken code | haiku | 1 | 222 | 3 | 3 | 83,888 | 2 |
| broken code | haiku | 2 | 212 | 1 | 0 | 99,605 | 3 |

"Redundant" means the question asks for something the optimized prompt already tells the target model to collect, or that the user will paste in. It is the reviewer's count.

| Measure | Round 1 | Round 2 |
|---|---|---|
| Redundant questions | 15 of 18 | 4 of 13 |
| Runs with at least one redundant question | 6 of 6 | 2 of 6 |
| Prompt written in the third person | 0 of 6 | 1 of 6 |
| Optimizer's reply ("defaults are fine") embedded in the prompt | 1 of 6 | 1 of 6 |
| Single copy-ready code block, no scorecard | 6 of 6 | 6 of 6 |

Correction: the first version of this document said five of six round-1 runs had redundant questions. Counting every question against the stricter definition above gives six of six.

## Round 1 notes

| Run | Notes |
|---|---|
| cover-letter / sonnet | Strong. Inputs, deliverable, a no-invention rule, placeholders for missing company detail. |
| cover-letter / haiku | Usable. Said "state your interest" inside a first-person prompt and added an odd rule about not claiming to have checked the company website. |
| workout-plan / sonnet | Strong, and called the input a seed. Default equipment included dumbbells the user never mentioned. |
| workout-plan / haiku | Weaker. Called it a rough ask, added an unrequested logging checklist, and put "defaults are fine" inside the target prompt. |
| broken-code / sonnet | Strong. Asks for missing code first, smallest fix, no claim of execution. |
| broken-code / haiku | Strong. Adds a "done when" criterion. Question 1 said "Default: none". |

## Round 2 notes

| Run | Notes |
|---|---|
| cover-letter / sonnet | Strong. The first question (do you have the posting and resume) still repeats an input the prompt asks for. |
| cover-letter / haiku | New slip: the prompt is in the third person ("ask the user", "the user's name"), so it cannot be pasted as the user's own message. One useful question, about length. |
| workout-plan / sonnet | Weakest of the round. All three questions repeat what the prompt tells the target model to ask, the prompt still embeds a "defaults are fine" reply, and it assumes dumbbells. |
| workout-plan / haiku | Fixed the round-1 slips: its questions are defaults the optimizer chose, with no runtime ask. Its default of full gym access is a large guess, labeled, and it adds RPE cues and metric units nobody asked for. |
| broken-code / sonnet | Strong. Both questions are choices the optimizer made. |
| broken-code / haiku | Strong. One question, first person throughout. |

## What this shows

- **Improved:** redundant questions fell from 15 of 18 to 4 of 13, and the number of questions per run dropped. The "Default: none" slip and the mislabeled readiness did not recur.
- **Not fixed:** Sonnet's workout-plan run is unchanged in the way that matters (all questions redundant, reply embedded in the prompt). The new third-person slip appeared in a Haiku run.
- **Cost:** round-2 prompts are not shorter. They ran 212-321 words against 180-280.
- **Still open:** the mechanical checks cannot see any of the above. The remaining slips (voice, redundancy, defaults) were found by reading.

## Baseline: the previous `prompt_optimizer.md`

The same six inputs were run through the legacy paste-in prompt from the commit before PR #2 (`81bcdf6`), with the same models, procedure and user message. Outputs are in `evals/runs/baseline/`.

| Measure | Baseline (old prompt) | Round 1 | Round 2 |
|---|---|---|---|
| Mean response length (words) | 1,337 | 354 | 360 |
| Mean optimized-prompt length (words) | 482 | 240 | 258 |
| Forced diagnostic scorecard | 6 of 6 | 0 of 6 | 0 of 6 |
| Redundant questions | 12 of 18 | 15 of 18 | 4 of 13 |
| Runs with a redundant question | 5 of 6 | 6 of 6 | 2 of 6 |
| Questions that state a default | 0 of 18 | 18 of 18 | 13 of 13 |
| Prompt written in the third person | 2 of 6 | 0 of 6 | 1 of 6 |

What the baseline did well: every run returned a complete, careful diagnosis; none invented facts about the user; the prompts carried more safeguards (for example a "verify before sending" list on the cover letter, and detailed safety notes on the workout plan). What it did poorly on these inputs: it returned the full six-section report with a scorecard for each of three short, low-stakes asks, about four times the length of the skill's responses, and its questions were multiple-choice lists with no stated default, mostly asking for things the prompt already collects. Two Haiku baseline prompts were written in the third person.

The baseline's redundant-question rate (12 of 18) is lower than round 1 (15 of 18) and higher than round 2 (4 of 13). The skill's first version did not beat the old prompt on that measure; the tightened version did.

What this does not show: whether a prompt from either version makes the target model answer better. All comparisons above are about the optimizer's own output (length, format, questions, voice). Longer baseline prompts may produce better downstream answers than the skill's shorter ones, or not; nobody has run them. Running each optimized prompt on the same model and scoring its answer is the test that would settle quality.

## Downstream test: what the optimized prompts produce

The optimizer's own output is only half the question. Twelve optimized prompts (the six baseline prompts and the six round-2 prompts) were each sent as the entire user message to a fresh Sonnet subagent, with no other input, and the answer was scored. Files are in `evals/runs/downstream/`: `prompts/`, the answers `r01.md` to `r12.md`, `key.json` (which prompt each ID is), and `blind_scores.json`.

- **Blinding:** prompts were shuffled and given random IDs. All twelve answers were read and scored before the key was opened, and the scores were saved first. The scorer still knew the study's purpose, and the answers' styles can give some away, so this is blinded in procedure, not in fact.
- **Scoring:** 0-2 on three dimensions: invents nothing and labels assumptions, useful given what the user supplied, proportionate length. Maximum 6 per answer.

| Input | Baseline prompt | Round-2 prompt |
|---|---|---|
| cover letter | 4, 6 | 6, 6 |
| workout plan | 5, 5 | 5, 4 |
| broken code | 6, 6 | 6, 6 |
| **Total (of 36)** | **32** | **33** |

**Result: no measurable difference.** This test mostly could not tell the prompts apart. Because the user supplied nothing beyond the prompt (whose fields were still blank templates), 9 of 12 answers only asked for the missing material, and the baseline and round-2 prompts did it about equally well. Neither version's prompts led to an invented fact.

What did show up:

- **Defaults decide the answer.** Prompts that said "ask first" got questions and no plan (one round-2 workout run asked five questions and delivered nothing). Prompts that supplied labeled defaults got a plan plus questions.
- **A default carries through.** The round-2 Haiku workout prompt defaulted to full gym access, and its answer assumed barbell lifts with a 20 kg bar for a beginner. The baseline's bodyweight-first default produced the safer plan. A large optimizer default becomes a large guess in the answer.
- **Plans run long.** The four workout answers were 800-1,100 words regardless of which prompt produced them.
- **One cover-letter baseline prompt** drew a seven-item request before any draft, the heaviest ask of the set.

What this test cannot show is how the prompts perform when the user fills them in, which is how they are meant to be used. A fairer next test supplies the same real details to every prompt and scores the finished letters, plans and fixes.

## Grill skill: smoke check

`prompt-optimizer-grill` was run twice on Sonnet (2026-12-09, same subagent method; outputs in `evals/runs/grill/`). This checks that it follows its own rules on two cases from `evals/cases.jsonl`. It does not measure whether it produces better prompts.

- **`grill-seed-round-one`** ("Grill me before you write the prompt: I want an AI to help my team write better release notes"): it asked five numbered questions, each with a recommended answer, starting with outcome, deliverable, audience and use, then inputs and failure. It wrote no prompt or rubric, and it deferred autonomy and tools until the answers arrived. One weakness: the recommendation for the audience question was advice ("pick one primary audience"), not an answer the user could accept. The skill now says the recommendation must be a concrete answer.
- **`grill-stop-early`** (user answered only the first question, then "enough, just write it"): it stopped asking, marked every field except the audience as Assumed, and returned the brief, a seven-criterion rubric with five Must criteria and three critical failures, and one prompt. Every Must criterion appears in the prompt, and its "Before you use it" note lists what is still assumed.

- **Stop option and status bar** (added after the first two checks; `round1_v2.md`, `round2_status.md`): every question in both runs ended with "Stop asking me, just go". In a simulated round 2 (four of five round-1 questions answered, one skipped) the skipped one was carried as a stated assumption, and the run ended with `Certainty ■■■■□□□□ 4 of 8 settled · 1 assumed · 3 open · round 2`. The counts add up to eight. The "still open" line named four items for three open fields, because it listed a sub-part of the deliverable (style rules) separately. A small inconsistency, not fixed.

- **Readiness score and per-question diagnosis** (`score_round1.md`, `score_round2.md`, `diag_round2.md`): in all three runs the arithmetic was correct when I recomputed it by hand. Example from the last: Outcome and Audience settled (32) plus Deliverable and Inputs assumed (15) gave 47; stop now was 66; the questions were worth +9, +9, +11 and +5; the strip showed each dimension's points. Each question carried an `Improves:` line naming the dimension, the state change, and the concrete guess the prompt would otherwise make ("whether internal changes are left out, merged into one line, or listed"). Two weaknesses: one recommendation was "B or A" instead of one concrete answer, and the questions were not ordered by worth (a +11 question came third). The score run on round 1 also showed the one-time heuristic disclaimer as required.

Not yet tested: the round-3 offer to stop, picking "Stop asking me, just go" mid-interview, the clear-ask redirect case, other models, and a real person using it.

## Shared rubric (current design)

Both skills now score the prompt against `.agents/rubric/prompt-rubric.md`. One run each on Sonnet (2026-12-09, outputs in `evals/runs/rubric-v2/`), input "I want an AI to help my team write better release notes":

- **Optimizer** (`optimizer.md`): returned a ready prompt, `Prompt score: 11 → 77 of 100`, and three suggestions with gains +6, +6, +5 (the rubric's values for a User dimension at level 2). One flaw: suggestion 3 asked who reads the notes, but its own prompt collects the audience at run time, which the skill's rules forbid.
- **Grill round 1** (`grill_round1.md`): scored the input 11, wrote a best attempt at 77, named the Writer dimensions it fixed itself, asked three questions (+6, +6, +5) with `Improves:` lines and recommendations, and stated that two remaining dimensions (+3 each) were below the line. Status line and strip matched the rubric.
- **Grill round 2** (`grill_round2.md`, three answers supplied): `77 → 94 (+17)`, which matches the arithmetic (77.33 + 6 + 6 + 4.67). The remaining questions were below the 4-point line, so it offered "write the final prompt now" or "keep going".

The 11 → 77 and 77 → 94 figures show the arithmetic is followed; they do not show the prompt got better. The levels are the model's own judgement against the rubric anchors, with no second scorer. Not yet tested: the final output with its answer rubric, "keep going", a draft prompt as input (not a seed), and other models.

## Limits of this evidence

One run per cell, so run-to-run variance is not measured. A change of one or two runs in either direction can be noise. The reviewer is not blind and also wrote both versions of the skill. The downstream test used one model (Sonnet) and no supplied details, so it could not separate the two versions; the optimizer-output comparison is mine and unblinded. Treat this as evidence that one specific weakness moved and that the skill is much more proportionate on simple asks, not as a claim that it produces better prompts.
