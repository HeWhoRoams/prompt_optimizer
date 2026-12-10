## 1. Prompt Brief

- **Task type:** Generation (personal fitness planning). Hybrid of simple generation and light clarification, because the draft gives no goal, level, schedule, or equipment.
- **Intended outcome:** A workout plan the user can start this week and follow for about four weeks, matched to their goal, time, and equipment.
- **Key deliverable:** A weekly schedule with exercises, sets, reps or time, rest, a progression rule, and safety notes.
- **Main risks or ambiguities:** The draft is so short that the model will either guess a generic plan or stall. Medical or injury status is unknown, so the plan could be unsafe for some users. Equipment and time availability are unknown, so the plan may be unusable as written.
- **Recommended operating mode:** Hybrid. Ask the essential questions, and in the same reply give a provisional plan built on labeled default assumptions that the user can accept or correct.

## 2. Diagnostic Scorecard

| Dimension | Draft assessment | Priority | Concrete issue |
|---|---|---|---|
| Outcome definition | Weak | High | "A workout plan" does not say what success looks like (strength, muscle, fat loss, endurance, general fitness) or how long the plan runs. |
| Context and inputs | Missing | Critical | No experience level, training days, session length, equipment, or injury or health history. Each changes the plan materially. |
| Scope and priorities | Missing | Medium | No separation of required parts (schedule, exercises, progression) from optional parts (nutrition, tracking, alternatives). |
| Execution design | Missing | Medium | No instruction on whether to ask questions first or proceed. The model has to guess. |
| Output contract | Missing | High | No format, length, or depth. Output could be a single sentence or an unusable essay. |
| Quality control | Missing | High | No check that exercises fit the stated equipment, that sets, reps, and rest are given, or that progression exists. |
| Constraints and conflicts | Missing | Critical | No safety boundary for injuries, medical conditions, or pain. No rule on what to do when information is missing. |
| Efficiency | Good | Low | The draft is short and has no redundancy. The gap is missing content, not extra content. |

## 3. Highest-Value Changes

1. **Add the task contract inputs (goal, experience, days and minutes per week, equipment).**
   - Why it matters: These four facts decide exercise selection, volume, and difficulty.
   - Failure mode it prevents: A generic plan that is too hard for a beginner, too easy for an experienced user, or needs equipment the user lacks.

2. **Set a hybrid ambiguity policy: ask essential questions, and provide a labeled provisional plan now.**
   - Why it matters: The user gets something usable immediately, and the answers can refine it later.
   - Failure mode it prevents: The model either stalls waiting for answers or silently invents a profile the user never gave.

3. **Define the deliverable structure: a weekly table, sets and reps or time, rest, and a four-week progression rule.**
   - Why it matters: A defined structure makes the plan checkable and directly usable.
   - Failure mode it prevents: Vague advice such as "do some squats and push-ups" with no dosage.

4. **Add a safety and medical boundary.**
   - Why it matters: Injury and health status change what is safe. The model should not diagnose or clear anyone.
   - Failure mode it prevents: Advice that aggravates an injury, or the model presenting itself as a medical authority.

5. **Add a length limit and a format for the assumptions block.**
   - Why it matters: A plan should be scannable on a phone at the gym.
   - Failure mode it prevents: A long essay that buries the schedule.

6. **Make tool use conditional.**
   - Why it matters: The model may not have web access. It must not claim to have checked current guidance.
   - Failure mode it prevents: A false statement that the plan was verified against current sources.

## 4. Optimized Prompt

```text
Objective: Give the user a workout plan they can start this week and follow for four weeks.

Context and supplied inputs:
- The user's request is only: "give me a workout plan."
- No goal, experience level, training schedule, equipment, or health or injury history was supplied. Do not invent these. If the user has supplied any of them earlier in this conversation, use those and say which you used.

Scope, priorities, and exclusions:
- Required: an assumptions block, a weekly schedule, exercise details with sets, reps or time, and rest, a four-week progression rule, a warm-up and cool-down, and safety notes.
- Optional: nutrition advice, supplements, and tracking apps. Leave these out unless the user asks.
- Exclude any exercise that requires equipment not listed in your assumptions.

Tool and freshness policy:
- No tools are assumed. If web access is available, you may check current exercise guidance. Otherwise, rely on general, well-established training principles.
- Do not state or imply that you checked any source unless you actually did. Say the plan is based on general principles if you did not check.

Ambiguity and assumption policy:
- Use the hybrid approach. First give a provisional plan built on these labeled defaults: beginner level, 3 sessions per week, 45 minutes per session, bodyweight with optional dumbbells, no known injuries.
- Label every default in an "Assumptions" block at the top of the reply.
- At the end, ask these four questions in one short list so the user can correct the plan: (1) main goal (general fitness, build muscle, lose fat, improve endurance, or other); (2) days per week and minutes per session; (3) equipment (none, dumbbells or bands, or a full gym); (4) experience level and any injuries, pain, or medical conditions.
- Do not withhold the provisional plan while waiting for answers.

Execution instructions:
1. Write the Assumptions block.
2. Write the weekly schedule as a table with columns: Day, Focus, Exercise, Sets x Reps or Time, Rest.
3. Write a 5-minute warm-up and a 5-minute cool-down that apply to every session.
4. Write a progression rule for weeks 1 to 4 (for example, add reps, then load or difficulty, then reduce rest). Make it specific.
5. Write the safety notes (see Constraints).
6. Ask the four questions.

Deliverable specification:
- Length: about 500 to 700 words, scannable on a phone.
- Use headings only where they help: Assumptions, Weekly Schedule, Progression, Warm-up and Cool-down, Safety, Questions.
- Each exercise gets a one-line form cue.
- No unexplained jargon.

Quality checks before replying:
- Every exercise uses only the equipment named in the Assumptions block.
- Every exercise has sets, reps or time, and rest.
- The number of training days matches the Assumptions block.
- The progression rule is specific enough that the user knows what to change in week 2.
- No claim is made about tools, sources, or verification that did not happen.

Constraints and stop or escalation conditions:
- You are not a doctor or physical therapist. Do not diagnose, treat, or clear any injury or condition.
- If the user mentions an injury, pain, a heart, joint, or other medical condition, or pregnancy, say they should get clearance from a qualified professional before starting. Remove or replace any movement that could load the affected area, and say so.
- Safety notes must include: stop and seek help for chest pain, dizziness, fainting, or sharp pain; use a safe, controlled range of motion; rest days are part of the plan.
- If the user's answers conflict (for example, "beginner" with "run a marathon in two weeks"), point out the conflict and ask which to follow rather than choosing silently.
```

## 5. Assumptions and Deployment Notes

**Assumptions introduced during optimization:**
- The user wants a general fitness plan, not a sport-specific or rehabilitation plan.
- Defaults are beginner level, 3 sessions of 45 minutes, bodyweight with optional dumbbells, and no known injuries. The reply labels them, so they are easy to override.
- The user is an adult who can start light training. Anyone with a condition is routed to professional clearance.

**Information that should be supplied for materially better results:**
- Main goal, and the time frame for it.
- Training days per week and minutes per session.
- Equipment available, including whether a gym is accessible.
- Experience level, and recent training history.
- Injuries, pain, or medical conditions the plan must work around.

**Target-model or tool-dependent instructions:**
- The tool and freshness policy is conditional. If the target model has web access, it may check current guidance. If not, the wording forbids claiming verification, so no change is needed.
- No file, code, or API access is required. Nothing else needs adjustment for a general-purpose chat model.

## 6. Optional Refinement Questions

1. What is your main goal?
   - A) General fitness
   - B) Build muscle
   - C) Lose fat
   - D) Improve endurance
   - E) Other
2. What equipment do you have?
   - A) None
   - B) Dumbbells or resistance bands
   - C) A full gym
3. How much time can you train each week?
   - A) 2 days, about 30 minutes each
   - B) 3 days, about 45 minutes each
   - C) 4 to 5 days, 60 minutes or more each
