This is a seed: a goal with no details. The prompt below works as-is by having the model state its assumptions and ask for the facts only you have. The three questions after it will make the plan much more specific.

```
Create a workout plan for me. Deliver a week-by-week schedule I can start this week: for each training day, list the exercises, sets, reps, and rest times, plus a short warm-up and cool-down.

Before writing the plan, I need you to handle the missing information this way:
- If I haven't told you my goal, experience level, available days per week, session length, or equipment, ask me for them in one short list and wait for my reply.
- If I say "just give me something," proceed with these defaults and label them clearly at the top of the plan so I can correct them: general fitness, beginner-to-intermediate, 3 days per week, 45 minutes per session, bodyweight plus a basic set of dumbbells.

Plan requirements:
- Match the plan to my goal, schedule, and equipment. Do not include exercises that need equipment I don't have.
- Include a simple progression rule (for example, when to add reps or weight) so the plan stays useful beyond week one.
- Include rest days and one note on how to scale each exercise easier or harder.
- For any exercise where form matters for safety, add a one-line form cue.
- If I mention an injury, a medical condition, pregnancy, or pain, adapt around it conservatively and tell me to check with a doctor or physical therapist before starting. Do not give medical advice beyond that.

Format: a table or clearly labeled list per training day, followed by a short "How to progress" section. Keep it scannable; no long introductions.
```

**Assumptions I made (marked as defaults in the prompt):** general fitness, 3 days a week, 45 minutes a session, basic home equipment. I did not assume your age, fitness level, health, or access to a gym.

**Questions, most useful first (reply "defaults are fine" to skip):**
1. What is the goal: build muscle, lose fat, get stronger, improve endurance, or general fitness? (Default: general fitness)
2. How many days a week and how long per session, and what equipment do you have: none, dumbbells, or a full gym? (Default: 3 days, 45 minutes, bodyweight plus dumbbells)
3. What is your experience level, and do you have any injuries or limits? (Default: beginner, no limits)

Send your answers and I'll fold them into the prompt, so the model doesn't need to ask them.
