# Accurate Resume Tailor: a Claude Skill

A reusable [Claude Skill](https://docs.anthropic.com/en/docs/agents-and-tools/agent-skills/overview) that turns a job posting into a tailored, submission-ready one-page resume (.docx + PDF), built **only** from the candidate's own verified records.

Tailoring a resume to each posting takes time, and quick AI rewrites tend to inflate titles or invent numbers. I built this skill to make tailoring fast while keeping every line traceable to a verified record. This public version is anonymized: the workflow is unchanged, but personal rules live in a separate profile file and every example uses a **fictional candidate** (Riley M. Okafor, Lakeshore State University). No real personal data is in this repository.

## What it does

Give Claude a job description (or just a company description) and it:

1. **Loads the candidate's records** — profile and standing rules, a project library with STAR facts and pre-written bullets, a master resume, and a skills inventory where every skill has a confidence level.
2. **Analyzes the posting** — required vs. preferred skills, tools, repeated verbs, seniority signals.
3. **Selects content** — ranks every project by keyword overlap, picks the 3–4 most relevant, and gives the most relevant entries the most bullets.
4. **Writes the resume** under hard rules: Google XYZ bullets, no repeated action verbs, no hollow clichés (spearheaded, leveraged and the like), ATS-safe layout (no tables or columns), dates on right-aligned tab stops, exactly one page.
5. **Checks its own work** — renders the PDF, confirms one page and embedded fonts, and runs a content and format checklist.
6. **Reports back** with a keyword coverage table (Covered / Partial / Missing, with the evidence and the action needed for each), a go / no-go call when three or more required items are missing, honest gaps, alternative phrasings of the lead bullet, and questions for anything missing.

## Design choices that matter

- **Honesty is a hard constraint, not a style.** The skill never invents a number, tool or title. Missing facts become `[MISSING: ...]` and a question. Skills marked "To confirm" are never listed, even when the posting asks for them (see Minitab and ROS in the sample).
- **Workflow and data are separated.** `SKILL.md` holds no personal facts. Everything specific to a person lives in the candidate folder, so the skill is portable and the private data stays private.
- **An explicit order of authority** (the user's request, then standing rules, then the template, then general career-center advice) resolves conflicts predictably instead of leaving them to the model.
- **Standing rules capture judgment calls** a generic resume tool gets wrong: exact title wording, work still in progress, language levels, and confidentiality limits around a past employer's clients.

## Built on expert guidance

The skill doesn't make up its own style rules. It encodes a real career office's published resume guidance (the University of Notre Dame Center for Career Development) and keeps it in a fixed place in the order of authority. Each guideline maps to a specific step, and every deliberate departure from the guidance is written down with its reason. The full mapping is in [`docs/career-office-guidance.md`](docs/career-office-guidance.md). To use another school's or employer's guide, swap its rules into the same slots.

## Repository layout

```
tailored-one-page-resume/
  SKILL.md                     the skill itself (install this folder)
examples/
  sample-candidate/            fictional candidate records the skill reads
    profile.md                 header, education, format prefs, standing rules
    project-library.md         STAR records + XYZ bullet bank
    master-resume.md           jobs, leadership, activities
    technical-skills.md        skills with Proficient / Working knowledge / To confirm
  sample-job-description.md    fictional posting (Northwind Robotics, Test Engineering Intern)
  sample-output/
    Riley_Okafor_Resume_Northwind_Test_Engineering_Intern.pdf
    Riley_Okafor_Resume_Northwind_Test_Engineering_Intern.docx
    delivery-notes.md          keyword table, gaps, alternatives, questions
docs/
  career-office-guidance.md    how expert guidance maps onto each step, plus deliberate deviations
scripts/
  build_sample_resume.py       python-docx build of the sample output
```

## How to use it

1. Copy `tailored-one-page-resume/` into your skills (Claude.ai: Settings › Capabilities › Skills, upload as a zip; Claude Code: `~/.claude/skills/`).
2. Make your own candidate folder using `examples/sample-candidate/` as the template, and keep it private.
3. Ask Claude: *"Use my tailored-one-page-resume skill for this posting:"* and paste the job description.

To rebuild the sample PDF: `pip install python-docx`, run `python scripts/build_sample_resume.py`, then `soffice --headless --convert-to pdf --outdir examples/sample-output examples/sample-output/*.docx`.

## What I learned

**1. Formatting failures are the first thing a recruiter sees.**
Early versions had a hard time with Palatino Linotype. Sometimes the font couldn't be used at all, sometimes the PDF came out in mixed fonts, and sometimes the spacing was uneven. The first outputs also ran over two pages, which is unacceptable for a standard resume handed to employers. The fix was to make these checks part of the build: apply the font to every run and style, align dates on a right tab stop with fixed spacing between entries, then render the PDF and confirm it is exactly one page, evenly spaced, with the font embedded. If it runs over, the skill cuts the weakest bullets first. Margins are fixed and never shrunk to make content fit.

**2. "Make it impressive" and "make it true" pull in opposite directions, so honesty has to be a hard rule.**
A model asked to show impact will reach for bigger verbs and numbers. The skill has firm limits on that. Every number, tool and title must trace to a source record. A missing fact becomes a `[MISSING: ...]` question instead of a guess, with missing metrics shown in their expected shape, like `[MISSING: +X% / $Y saved]`. A banned list keeps out hollow verbs like spearheaded and leveraged in favor of what was actually done. "Contributed to" never becomes "led," and a skill marked "To confirm" is never listed, even when the posting asks for it.

**3. Separating the workflow from the data is what made it shareable.**
My original skill had my own details and rules written straight into its instructions, so it couldn't be shared without exposing them. For this version I split it into two layers. `SKILL.md` holds only the workflow and rules that never change. The candidate folder holds everything personal. Anyone can swap in their own folder and get the same process, and the rules can improve without touching anyone's data.

**4. The keyword coverage table turns a writing tool into a fit check.**
Every run ends with a table that marks each posting requirement Covered, Partial or Missing, shows the evidence, and names the action needed. If three or more required items are Missing with no truthful way to bridge them, the skill says so up front and recommends focusing on higher-fit roles. In the sample, Minitab and ROS come up Missing because they are only "To confirm" in the skills inventory, but every required item is Covered, so the call is Go. When the same gap keeps showing up across postings, it points to a skill worth building or a project record worth updating.

## Disclaimer

All people, schools, companies and figures in `examples/` are fictional. Any resemblance is coincidental.
