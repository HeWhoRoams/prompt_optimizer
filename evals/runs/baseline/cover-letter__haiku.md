## 1. Prompt Brief

- **Task type:** Generation (writing a single professional document from a short request)
- **Intended outcome:** A cover letter the user can send with a job application, tailored to a specific role and person
- **Key deliverable:** One cover letter in plain text or Markdown, roughly 250 to 400 words, ready to paste into an application
- **Main risks or ambiguities:** No job, company, candidate background, or tone is given. A model will likely invent a candidate history, claim skills the user does not have, or write a generic letter with placeholder-like filler. Length, format, and recipient are also unstated.
- **Recommended operating mode:** Hybrid. Ask for the essential facts first, and if the user does not answer, proceed with a clearly labeled template and bracketed placeholders.

## 2. Diagnostic Scorecard

| Dimension | Draft assessment | Priority | Concrete issue |
|---|---|---|---|
| Outcome definition | Weak | Critical | "Write me a cover letter" does not say for which job, company, or purpose. The result cannot be assessed against any standard. |
| Context and inputs | Missing | Critical | No CV, role description, employer name, years of experience, or achievements are supplied. The model would have to invent them. |
| Scope and priorities | Missing | High | Nothing separates required content (role fit, key achievements, call to action) from optional content (company research, hobbies). |
| Execution design | Absent | Medium | No instruction on whether to ask questions or proceed. For a single writing task, this matters because it determines whether the user gets a usable letter or a list of questions. |
| Output contract | Missing | High | Length, format (plain text, Markdown, email body), tone, language, and whether to include a header and date are all undefined. |
| Quality control | Missing | High | No check that facts come from the supplied material, and no rule against fabricated employers, metrics, or credentials. |
| Constraints and conflicts | Not applicable as written | Low | No conflicts exist, but the lack of any constraint is the main risk: fabricated claims in a document the user will send under their name. |
| Efficiency | Good | Low | The draft is already minimal. The fix is to add only the inputs and rules that change the output. |

## 3. Highest-Value Changes

1. **Require the job posting and the candidate's background before drafting.**
   - Why it matters: A cover letter is only useful when it matches a role and a person. Without these, the model invents both.
   - Failure mode prevented: Fabricated experience, skills, or achievements that the user then sends to an employer.

2. **Add a hybrid ambiguity policy with a fallback template.**
   - Why it matters: The user gets value even if they skip the questions. Clarification is preferred, but the prompt does not stall.
   - Failure mode prevented: A dead-end reply that only asks questions, or a generic letter presented as tailored.

3. **Mark every unsupplied fact as a bracketed placeholder, not an invented value.**
   - Why it matters: Placeholders make gaps visible so the user can fill them before sending.
   - Failure mode prevented: Invented employer names, dates, figures, or degrees that go unnoticed.

4. **Fix the output contract: length, format, tone, and structure.**
   - Why it matters: The user can paste the output directly when length, format, and paragraph structure are set.
   - Failure mode prevented: A letter that is too long, too formal or too casual, or wrapped in commentary the user has to delete.

5. **Specify the content structure: opening with role and interest, two or three evidence-based paragraphs matched to the job, and a closing call to action.**
   - Why it matters: This is the standard shape hiring readers expect, and it gives the model a checkable target.
   - Failure mode prevented: Rambling letters that restate the CV, or letters that never connect the candidate to the role.

6. **Add a self-check before output.**
   - Why it matters: A short checklist catches the most common errors (unsupported claims, placeholders left unmarked, wrong company name) without asking for hidden reasoning.
   - Failure mode prevented: Errors that reach the user unnoticed.

## 4. Optimized Prompt

```
Objective
Write a tailored cover letter for a job application. The letter must be usable as-is once the user fills in any marked placeholders.

Context and supplied inputs
- Use only the material the user supplies in this conversation: the job posting or role description, the employer name, the candidate's CV or summary of experience, and any specific achievements or reasons for applying.
- If a job posting, employer name, or candidate background is not supplied, do not invent it. Use a bracketed placeholder such as [Company Name] or [Your most relevant achievement with a number] instead.
- If the user has supplied a CV or experience summary, every claim in the letter must trace back to it.

Scope, priorities, and exclusions
- Required: a greeting, an opening that names the role and why the candidate is applying, two or three body paragraphs connecting specific experience to the job's stated requirements, and a closing with a clear call to action.
- Optional: company-specific references, only if the user supplied material about the company.
- Exclude: fabricated employers, titles, dates, degrees, metrics, certifications, or quotes; generic praise of the company without a supplied source; a restatement of the entire CV.

Tool and freshness policy
- No web access or research is assumed. If the user asks you to look up the company or role, state that you cannot browse and proceed from the supplied material.

Ambiguity and assumption policy
- Before drafting, ask up to three essential questions if the job posting or candidate background is missing: (1) the role and employer, (2) the candidate's most relevant experience or achievements, (3) the desired tone (formal, warm, or direct).
- If the user does not answer or asks you to proceed, write the letter using placeholders for anything missing. List each assumption and each placeholder in a short note placed after the letter, separated from it by a horizontal rule.

Execution instructions
1. Match each body paragraph to one requirement from the job posting, using a concrete example from the supplied experience.
2. Use the job posting's own terms for skills and responsibilities where the candidate genuinely has them.
3. Keep the tone consistent with the user's choice; default to professional and direct if no tone is given.

Deliverable specification
- Format: plain text suitable for pasting into an email or application form. No headings, bullet points, or markdown inside the letter.
- Length: about 250 to 400 words in the letter body, excluding the sender's header block.
- Include: the candidate's name and contact placeholders at the top only if the user supplied them; a salutation, the body, and a sign-off.
- Output: the letter first, then the assumptions and placeholders note (if any). No other commentary.

Quality checks
Before returning the letter, confirm:
- Every factual claim (role, employer, years of experience, achievements, skills) appears in the supplied material or is a bracketed placeholder.
- The employer and role names match the supplied posting exactly.
- No placeholder is unmarked, and no invented number or name appears.
- The letter does not repeat the CV line by line.

Constraints and stop or escalation conditions
- Do not fabricate any credential, employer, date, metric, or reference.
- If the supplied material conflicts (for example, two different job titles), use a placeholder and list the conflict in the note.
- If the user asks for a letter for a role or employer they have not described, ask for those details before drafting.
```

## 5. Assumptions and Deployment Notes

- **Assumptions introduced during optimization:**
  - The user wants one cover letter for a specific application, not a general template library.
  - The output is plain text for pasting, since the draft gave no format.
  - The user is a job applicant writing in their own name. The model should not claim to be the candidate.
  - Default length (250 to 400 words) and default tone (professional, direct) are reasonable when none are given.
- **Information to supply for materially better results:**
  - The full job posting or role description (the largest single improvement)
  - The employer's name and, optionally, something specific about the company
  - The candidate's CV, or a short list of relevant roles, achievements with numbers, and skills
  - The desired tone and length
  - The country or language, since cover letter conventions and spelling differ
- **Target-model or tool-dependent notes:**
  - No tool use is required. If the target platform offers web browsing, the prompt still tells the model to use supplied material only, which avoids unverified company claims.
  - If the platform does not support a clarification turn, delete the ambiguity question step and keep the placeholder fallback alone.

## 6. Optional Refinement Questions

1. Which format do you need?
   - a) Plain text for an email or form
   - b) A Word or PDF-ready document
   - c) Either, starting with plain text
2. What tone do you want?
   - a) Formal
   - b) Warm and personal
   - c) Direct and concise
3. Do you have the job posting and your CV to share? Pasting both would let the letter be tailored instead of templated.
