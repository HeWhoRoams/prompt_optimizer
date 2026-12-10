```
Create a workout plan I can start this week.

Before writing the plan, ask me up to 5 short questions about anything you need and I haven't told you: my main goal, my experience level, how many days a week and how many minutes per session I can train, what equipment I have access to, and any injuries or medical limits. If I reply "defaults are fine," use these assumptions and label them at the top of the plan:
- Goal: general fitness (strength plus basic cardio)
- Experience: beginner
- Schedule: 3 days a week, about 45 minutes per session
- Equipment: minimal (bodyweight plus a pair of dumbbells)
- Injuries: none

Deliverable: a 4-week plan with these parts.
1. A weekly schedule showing which days are training days and which are rest days.
2. For each session: a short warm-up, each exercise with sets x reps (or time), rest between sets, and a short cool-down.
3. A progression rule that says how to make it harder from week to week (for example, add reps or weight, or shorten rest).
4. One-line form cues for each exercise, plus an easier swap for any exercise a beginner might find too hard.

Constraints:
- Keep it realistic for the time and equipment I give you. Do not add exercises that need gear I haven't listed.
- Put the whole plan in tables or short lists that I can follow at the gym or at home.
- If I mention pain, an injury, or a medical condition, tell me to check with a doctor or physio before starting, and avoid exercises that load the affected area.
- You are not my doctor. Give general guidance only, and don't make claims about specific results or timelines.

The plan is good if I can follow it from the page alone, without looking anything up, and every session fits the time and equipment I gave you.
```

**Assumptions:** I treated this as a rough ask and kept your request, a workout plan, as the core. The goal, experience level, schedule, equipment, and injuries are my defaults. They are labeled inside the prompt and easy to change. The prompt tells the model to ask you for the real answers first, so the plan is not built on a guess about you.

**Questions (reply "defaults are fine" to skip any):**
1. What is your main goal? Default: general fitness. Other options are build muscle, lose fat, or train for a specific event.
2. Where will you train, and what gear do you have? Default: at home with dumbbells. The other option is a full gym.
3. How many days a week, and how long per session? Default: 3 days, 45 minutes.
