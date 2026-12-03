---
name: "tailored-one-page-resume"
description: "Use when the candidate gives a job description or company description and wants a tailored, submission-ready one-page resume (.docx + PDF) built from their candidate profile, master resume, project library and skills inventory."
---

# Tailored One-Page Resume

Turn a role description, or a general company description, into a polished one-page resume that is ready to submit right away. Build it only from the candidate's own records, and format it to the layout their career center (or the profile) specifies.

All personal facts and personal rules live in the **candidate folder**, not in this file. This file is the reusable workflow. Swap the candidate folder and the same skill works for anyone.

**Order of authority when rules conflict:**
1. The candidate's request in the moment
2. The candidate's standing rules in `profile.md`
3. The template layout (career center template, or the spec in Step 5)
4. General career-center checklists and tips

Career-center advice overrides the candidate's standing rules only when the evidence against them is overwhelming. The honesty rules are never overridden.

## Input

- **Required:** a job posting or role description, OR a general description of the company.
- **Optional:** company name, location, deadline, application portal, recruiter notes.
- If only a company description is given, infer the most likely role family (design, analysis, test, manufacturing, controls, analytics, supply chain, software, business-side, and so on) and state the inference at the top of the reply. Ask one short question only if two role families are equally plausible and would produce very different resumes.
- **Federal jobs** (USAJobs postings) need a federal resume instead: 2–5 pages, CCAR structure (Context, Challenge, Action, Result), hours per week, the exact keywords from the announcement, built in the USAJobs resume builder. Say so and confirm before building. Everything below covers civilian one-page resumes.

## Step 1: Load the source context (every time, before writing)

Read the current version of each source in the candidate folder. Never rely on a past session's copy.

| File | What it holds |
|---|---|
| `profile.md` | Contact header, education, GPA, current titles and dates, **standing rules** (excluded skills, title wording, confidentiality limits, format preferences) |
| `project-library.md` | One record per project: STAR facts (Situation, Task, Action, Result), tags, and a bank of ready XYZ bullets |
| `master-resume.md` | Every job, leadership role, activity and honor, with ready XYZ bullets |
| `technical-skills.md` | Each skill with a level: Proficient, Working knowledge, or To confirm. **Never list a "To confirm" skill.** |
| Template `.docx` (optional) | The career-center template, or a past resume to copy the *look* from. Take the format from it, never the facts. |

If a source can't be reached, say which one in a single line and continue. Never fill the gap from guesswork.

## Step 2: Analyze the role

List the required skills, preferred skills, tools, repeated verbs and seniority signals, then classify the role. The audience is the recruiter, not the candidate. Keep only what makes a recruiter think "this person is applying for this exact position." Leave out what the candidate is merely proud of.

## Step 3: Select content

- **Projects:** rank every library project by tag and keyword overlap with the posting. Pick 3–4, preferring relevance, then recency, then quantified results.
- **Bullet count follows relevance:** the most relevant entry gets the most bullets (3–4). Less relevant entries get 1–2 bullets, or a single line with no bullets. Remove or de-emphasize anything irrelevant.
- **Experience and leadership:** pull from the master resume, limited to the date range `profile.md` allows (for example, college-era only).
- **Differentiator:** if `profile.md` names one (a second major, a rare skill), surface it wherever it is true and relevant.
- **Keywords for ATS:** work the posting's exact keywords into the bullets and the skills section, but only where they truthfully describe what the candidate did. Never add a tool they didn't use.

## Step 4: Hard rules (never break)

**Honesty**
- Never invent a number, tool, result, title or responsibility. If a fact is missing, write `[MISSING: what is needed]` and ask. For a missing metric, show its expected shape, for example `[MISSING: +X% / $Y saved]`. Educated guesses are allowed only when labeled as guesses in the reply.
- Never upgrade a role. "Contributed to" never becomes "led." Say so explicitly if any wording sits closer to the line than the source.
- Flag any bullet that wouldn't survive "how exactly did you do that?"

**Candidate standing rules**
- Apply every rule in the `profile.md` "Standing rules" section: skills to leave off, exact title wording, work that is still in progress, language levels, and anything to de-emphasize.
- Apply every confidentiality limit in `profile.md` (for example, never naming an employer's clients). Don't add reminders about these rules inside the resume. Just follow them.
- Don't lead with or foreground AI assistance in any project.

## Step 5: Format (default spec; a template or `profile.md` can override)

**Page:** US Letter, exactly one page. Margins as set in `profile.md` (default 0.5"), fixed. Never change the margins to make content fit.

**Font:** the font named in `profile.md` (default Palatino Linotype) on every run and style.

**Sizes:** name 16 pt bold, centered, and always the largest text on the page. Body 10 pt; cut words before shrinking below 10 pt. Section headers bold, all caps, at body size, with a thin bottom border rule. No more than two sizes besides the name.

**Header:** line 1 is the name. Line 2, centered: email | phone | LinkedIn | location or mailing address, exactly as `profile.md` gives them. Show LinkedIn as the short custom URL, hyperlinked, with no underline. Proofread email and phone for l/1 and O/0 mix-ups.

**Entry layout**
- Line 1: the entry's most compelling element in bold (usually the organization or project name), a right tab, then City, ST.
- Line 2: title or course, a right tab, then dates.
- Use a right-aligned tab stop at the right margin. Never align with spaces or tables.
- About 5 pt between entries and a clear gap between sections.
- Dates: "Mon YYYY – Mon YYYY" or "Mon YYYY – Present" with en dashes, identical everywhere.

**ATS-safe structure:** no tables, columns, text boxes, headers or footers. Paragraph border rules are fine. No underlines anywhere. Bold and italics used sparingly and consistently.

**Sections** (tailor names to the role, e.g. "Test Engineering Projects"; never two "Related" headers)
1. **Education** first: school, City, ST, graduation date, degrees typed out in full (full name before any acronym), GPA if `profile.md` says to include it, recognizable honors (with a selectivity note if a recruiter wouldn't know them), study abroad, and Relevant Coursework only if it maps directly to the posting.
2. **Projects** and **Experience**, ordered by relevance to the role.
3. **Leadership & Activities:** context for each role (team size, scope, budget) and what the candidate contributed.
4. **Skills**, and **Interests** if space allows. Skills grouped in 3–7 lines, at least 3 aligned to the posting, covering technical tools, interpersonal skills, certifications and languages, stated accurately. Interests: 3–7 items, 2–3 tied to the work.

Reverse chronological order within every section. City, ST on every entry (country if outside the US). Never include an Objective or References.

## Step 6: Write the bullets

- **Form:** Google XYZ: "Accomplished [X] as measured by [Y], by doing [Z]." Result near the front, method after "by."
- **Wording:** start with a strong action verb; never repeat an action verb on the page; no pronouns and no passive voice; impact, not duties (no "Responsible for," "Helped," "Worked on").
- **Banned clichés:** never use hollow corporate verbs such as spearheaded, synergized, leveraged or orchestrated, and never inflate a plain duty into buzzwords. Use concrete, domain-accurate verbs that say what was actually done (built, measured, automated, redesigned, traced).
- **Metrics:** use one in every bullet where one exists. If one is hard to find, ask "How many? How often? How long?" against the source record, then ask the candidate rather than invent one.
- **Tense:** present for current roles, past for completed ones, never mixed within an entry.
- **Length:** one line where possible, never more than two. No ending periods.
- **Content:** every technical bullet names a tool or method. Abbreviations only if a recruiter would recognize them.

## Step 7: Build and check

1. Load the docx skill, then build the .docx from the template (or the Step 5 spec) with the profile font applied to every run and style.
2. Convert it to PDF. The PDF is what gets submitted.
3. Render the PDF and check it visually: exactly one page; dates and locations flush right; even spacing; no orphaned one-word lines; fonts embedded. If it runs over, cut the weakest bullets or entries first, then adjust font sizes. Never change the margins. Report what was cut or resized.
4. Proofread line by line for typos, consistent formatting, verb tense and repeated verbs.

## Step 8: Deliver

1. **Files:** `[First]_[Last]_Resume_[Company]_[Role].pdf` for submission, plus the matching .docx for edits.
2. **In the reply, briefly:**
   - A **keyword coverage table** with four columns: posting keyword or requirement (mark the required ones); status (**Covered**, **Partial** or **Missing**); resume evidence or placement; action needed. Partial means a related but not exact match, such as a different tool in the same family.
   - **Go / no-go:** if three or more *required* items are Missing with no truthful way to bridge them, say so at the top of the reply and recommend focusing on higher-fit roles. Still build the resume if the candidate asks.
   - Gaps: requirements the candidate can't honestly claim, with the closest project for each.
   - Two to three alternative phrasings of the most important bullet.
   - Any `[MISSING: ...]` items or labeled guesses, as questions (5 at most, highest value first).
   - A one-line reminder to check that dates and titles match LinkedIn and Handshake before submitting.
3. Don't recap the steps. Offer one next step if there's a real one, such as a matching cover letter.

## Final checklist (run before delivering)

**Content**
- [ ] Tailored to the posting; a recruiter can see the fit without reading a cover letter
- [ ] Posting keywords appear in bullets and skills, only where truthful
- [ ] No banned clichés (spearheaded, synergized, leveraged, orchestrated)
- [ ] Every number traces to a source record or the candidate's answer; no leftover placeholders
- [ ] No role inflation; every `profile.md` standing rule and confidentiality limit followed
- [ ] XYZ form, impact over duties, metrics wherever possible
- [ ] Unique action verbs, no pronouns, no passive voice, consistent tense, no ending periods
- [ ] Bullet counts proportional to relevance; differentiator included where it applies

**Format**
- [ ] Education first, degrees spelled out, GPA per profile, honors with context
- [ ] No objective, no references; header exactly as in `profile.md`
- [ ] Profile font throughout; name largest; at most two sizes besides the name
- [ ] ATS-safe: no tables, columns, text boxes, headers, footers or underlines
- [ ] Dates flush right on a tab stop; reverse chronological; City, ST on every entry
- [ ] Margins exactly as set; exactly one page; PDF delivered
