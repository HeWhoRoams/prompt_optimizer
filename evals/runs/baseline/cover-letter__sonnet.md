## 1. Prompt Brief

- **Task type:** Creative/professional generation (a persuasive business document).
- **Intended outcome:** A cover letter the user can send with a job application with little or no editing.
- **Key deliverable:** One finished cover letter, plus a short list of any placeholders or claims the user must verify.
- **Main risks or ambiguities:** The draft supplies no job, company, résumé, or experience. A model asked to "write a cover letter" will invent employers, achievements, and metrics, or produce a generic letter that could fit anyone. Tone, length, and country or industry conventions are also unspecified.
- **Recommended operating mode:** Hybrid. Ask for the essential inputs first. If the user supplies none, produce a clearly labeled template with bracketed placeholders instead of invented facts.

## 2. Diagnostic Scorecard

| Dimension | Draft assessment | Priority | Concrete issue |
|---|---|---|---|
| Outcome definition | Names the document type only | High | No target role, employer, or purpose. "Cover letter" is not assessable as good or bad without them. |
| Context and inputs | Absent | Critical | No résumé, job posting, or candidate background. The model has nothing true to write from. |
| Scope and priorities | Absent | Medium | No indication of what to emphasize (skills, career change, gap, referral) or what to avoid. |
| Execution design | Absent | Medium | Does not say whether to ask questions, draft immediately, or offer variants. |
| Output contract | Absent | High | No length, tone, format, or language. Output could be a 150-word note or a 600-word essay. |
| Quality control | Absent | High | Nothing prevents fabricated accomplishments or filler phrases ("I am writing to express my interest..."). |
| Constraints and conflicts | None stated, none conflicting | Low | Needs a no-fabrication rule and basic conventions (one page, specific to the role). |
| Efficiency | Very short, but too thin to be useful | Medium | The fix is a few targeted inputs and rules, not a long prompt. |

## 3. Highest-Value Changes

1. **Supply the job description and the user's background (résumé or key facts).**
   - Why it matters: The letter's value is the match between this person and this role.
   - Failure mode prevented: A generic letter, or one padded with invented experience.

2. **Add a no-fabrication rule with a placeholder convention.**
   - Why it matters: Cover letters make factual claims that the user signs their name to.
   - Failure mode prevented: Made-up employers, degrees, numbers, or achievements the user may not notice and send.

3. **Define the ambiguity behavior.**
   - Why it matters: Tells the model to ask for missing essentials, or to draft with labeled placeholders if the user wants speed.
   - Failure mode prevented: Either a stalled conversation or a silently guessed letter.

4. **Specify the output contract: length, tone, and structure.**
   - Why it matters: Hiring readers expect roughly 250-400 words, a clear opening, evidence, and a close.
   - Failure mode prevented: Over-long, over-formal, or template-sounding output.

5. **Add concrete quality checks.**
   - Why it matters: Makes "good" testable: names the role and company, uses specifics from the résumé, avoids clichés.
   - Failure mode prevented: Boilerplate that restates the résumé instead of arguing fit.

6. **Ask for a short list of claims to verify.**
   - Why it matters: Keeps the user in control of what they assert to an employer.
   - Failure mode prevented: Unchecked inferences going out under the user's name.

## 4. Optimized Prompt

```
Write a cover letter for me to send with a job application.

CONTEXT (replace the brackets; delete lines that don't apply)
- Role and company: [job title] at [company]
- Job posting: [paste the posting, or key requirements]
- My background: [paste résumé, or list: current/most recent role, years of experience, 3-5 relevant achievements with numbers if you have them, education, key skills]
- Why this role/company: [one or two real reasons, or "none, suggest angles from the posting"]
- Anything to address: [career change, employment gap, relocation, referral name, visa status, or "none"]
- Tone and region: [e.g., warm but professional / formal / startup-casual; US / UK / other]

HOW TO PROCEED
- If the job posting or my background is missing, ask me for them in one short message before writing. If I say to proceed anyway, write a template with [BRACKETED PLACEHOLDERS] where facts are needed.
- Never invent employers, titles, degrees, dates, metrics, or achievements. Use only what I provided. If a strong claim would need a fact I didn't give, leave a placeholder.
- Do not assume you can browse. Use only the text I supplied about the company; don't add company facts you can't confirm from it.

THE LETTER
- Length: 250-400 words, one page, 3-4 short paragraphs.
- Structure: (1) opening that names the role and gives a specific reason I fit, not "I am writing to apply"; (2) two or three of my strongest achievements matched to the posting's top requirements; (3) why this company or role, grounded in what I provided; (4) brief close with a clear next step.
- Voice: first person, plain and confident, matching the tone above. Avoid clichés ("team player," "passionate," "excited to leverage") and don't restate my résumé line by line.
- Format: ready to paste, with a greeting (use the hiring manager's name if I gave it, otherwise "Dear Hiring Team") and a sign-off with my name.

AFTER THE LETTER, add:
- "Verify before sending": a short list of any claims, numbers, or placeholders I need to confirm or fill in.
- One optional alternative opening line in a different tone.

Before finalizing, check: the role and company are named; every claim traces to my input; each paragraph supports fit for this specific role; length is within range.
```

## 5. Assumptions and Deployment Notes

- **Assumptions introduced:** Standard English-language professional cover letter; 250-400 words; the user wants a send-ready draft plus a verification list; the letter may be a template if no details are given.
- **Information that would materially improve results:** The actual job posting, the résumé or achievement list, the hiring manager's name, the target tone, and any sensitive issue (gap, career change) to handle deliberately.
- **Tool and model dependencies:** The prompt does not rely on browsing or file access. If your model can read an uploaded résumé or open a posting link, say so in the CONTEXT section and replace the paste fields with the attachment or URL. If the application portal has a word limit or a required format, add it under "THE LETTER".

## 6. Optional Refinement Questions

1. Do you already have a specific job posting and résumé to paste in?
   - a) Yes, both
   - b) Only one
   - c) Neither, I want a reusable template
2. What tone fits the employer best?
   - a) Formal/corporate
   - b) Warm/professional
   - c) Casual/startup
3. Is there anything sensitive to handle (career change, employment gap, relocation, no direct experience)?
