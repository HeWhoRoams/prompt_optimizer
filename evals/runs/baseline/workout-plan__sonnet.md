## 1. Prompt Brief

- **Task type:** Planning / generation (personalized fitness program).
- **Intended outcome:** A workout plan the user can actually follow.
- **Key deliverable:** A week-by-week (or repeating-week) schedule with exercises, sets, reps, rest, and progression.
- **Main risks or ambiguities:** The draft gives no goal, experience level, equipment, schedule, or health limits. The model could produce a generic plan that is too hard, too easy, or unsafe (for example, ignoring injuries).
- **Recommended operating mode:** Hybrid. Ask a few essential questions first. If the user does not answer, proceed with labeled assumptions (healthy adult, beginner-intermediate, general fitness, 3 days a week).

## 2. Diagnostic Scorecard

| Dimension | Draft assessment | Priority | Concrete issue |
|---|---|---|---|
| Outcome definition | Very weak | Critical | "Workout plan" does not say what the plan is for (fat loss, strength, muscle, endurance, general health). |
| Context and inputs | Missing | Critical | No age range, experience, equipment, injuries, or time available. |
| Scope and priorities | Missing | High | No duration (1 week or 12 weeks), days per week, or session length. Nutrition and cardio are not addressed. |
| Execution design | Not applicable but implied | Medium | The model has no rule for asking questions versus assuming. |
| Output contract | Missing | High | No format (table, list), level of detail, or units. |
| Quality control | Missing | High | No safety check, progression logic, or recovery guidance. |
| Constraints and conflicts | None stated | Medium | Nothing rules out unsafe or unrealistic advice. |
| Efficiency | Fine | Low | The draft is short, but too short to be useful. |

## 3. Highest-Value Changes

1. **Add a goal and experience level.** This sets exercise selection, volume, and intensity. It prevents a one-size-fits-all plan.
2. **Specify schedule and equipment.** Days per week, minutes per session, and gym versus home. It prevents a plan the user cannot do.
3. **Declare injuries and limitations.** It prevents unsafe exercise suggestions.
4. **Define the output format.** A weekly table with sets, reps, and rest, plus a progression rule. It prevents a vague list of exercises.
5. **Set an ambiguity policy.** Ask up to 3 questions, then proceed with labeled assumptions. It prevents both stalling and silent guessing.
6. **Add a short safety note.** General guidance only, with a prompt to see a professional for medical conditions. It prevents overreach.

## 4. Optimized Prompt

```
Create a personalized workout plan for me.

My details (fill in; anything left blank, ask me about it or state your assumption):
- Main goal: [fat loss / muscle gain / strength / endurance / general fitness]
- Experience: [beginner / intermediate / advanced]
- Days per week available: [e.g., 3]
- Time per session: [e.g., 45 minutes]
- Equipment: [full gym / dumbbells only / bodyweight only / other]
- Injuries, limitations, or health conditions: [none / describe]
- Age range and any other relevant context: [optional]

If key details above are missing, ask me up to 3 short questions first. If I don't answer, proceed with clearly labeled assumptions (healthy adult, beginner, general fitness, 3 days per week, 45 minutes, basic gym or dumbbells).

Deliverable:
- A [4]-week plan in a table: day, exercise, sets x reps, rest time, and a short note on form or effort (for example, RPE or "2 reps left in reserve").
- A warm-up and cool-down for each session type.
- A clear progression rule (for example, add weight or reps when all sets are completed with good form).
- Rest days and recovery guidance.
- Substitutions for 3-5 exercises in case I lack equipment or feel pain.

Quality checks:
- The plan fits my stated days, time, and equipment.
- Weekly volume is appropriate for my experience level.
- Muscle groups and movement patterns are balanced.

Constraints:
- Keep it practical and concise; no long motivational text.
- Do not give medical advice. If I mention an injury or condition, adjust conservatively and recommend I check with a doctor or physical therapist.
- Nutrition advice is out of scope unless I ask.
```

## 5. Assumptions and Deployment Notes

- **Assumptions introduced:** A 4-week plan length, and fallback defaults (healthy adult, beginner, 3 days, 45 minutes). These are in the prompt and can be edited.
- **Information that would improve results:** Goal, current fitness level, equipment, injuries, preferred exercises or ones to avoid, and any current routine.
- **Tool dependence:** None. The prompt works in any chat model without browsing or file access. If you want video links or current research cited, add "If web access is available, link a demonstration for each exercise."

## 6. Optional Refinement Questions

1. What is your main goal?
   a) Lose fat
   b) Build muscle
   c) Get stronger
   d) Improve endurance or general health
2. Where will you train?
   a) Full gym
   b) Home with dumbbells or bands
   c) Bodyweight only
3. How many days per week, and how long per session?
