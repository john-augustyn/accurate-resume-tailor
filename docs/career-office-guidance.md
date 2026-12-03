# How the skill follows career-office guidance

Recruiters and career counselors already know what a strong resume looks like, so the skill doesn't make up its own style rules. It encodes a real career office's published guidance and then records, in writing, every place it departs from that guidance and why.

The sample career office here is the **University of Notre Dame Center for Career Development (CCD)**, whose undergraduate resume guidance is public:

- [Resume](https://undergradcareers.nd.edu/preparation/professional-documents/resume/): ATS advice, formatting and the downloadable template
- [Resume Checklists](https://undergradcareers.nd.edu/preparation/professional-documents/resume/checklist/): the section-by-section checklist

Any school's or employer's guide can be swapped in the same way: put its rules into Steps 5–7 and the final checklist, and note any deviations in `profile.md`.

## Where the guidance sits in the order of authority

```
1. The candidate's request in the moment
2. The candidate's standing rules (profile.md)
3. The career-office template layout
4. The career-office checklist and tips
```

Expert guidance sits below the candidate's own standing rules, but it can override them when "the evidence against them is overwhelming." The honesty rules sit above everything and are never overridden.

## Guidance → how the skill applies it

| Career-office guidance | Where the skill enforces it |
|---|---|
| One page | Step 7 renders the PDF and fails the check if it runs over; weak bullets are cut first |
| Education directly after contact info, with "Anticipated May 20XX" | Step 5, Sections: Education always comes first |
| Cumulative GPA only if above 3.0 | `profile.md` GPA rule, checked in Step 5 |
| Explain less common honors and how selective they are | Step 5: "brief note on selectivity" (sample: "top 4% of incoming class") |
| Remove high school from junior year on | `profile.md` date range: college-era entries only |
| No objective, no "references available" | Step 5 and the final checklist |
| Custom LinkedIn URL, no street address | Step 5 header rules |
| Tailor section headers to the job | Step 5 (sample: "Test Engineering Projects") |
| A recruiter should see the target role without a cover letter | Step 2 analysis and the first line of the final checklist |
| Use the posting's exact keywords, without stuffing, and show how each skill was used | Step 3: keywords only where they truthfully describe the work; Step 8 keyword coverage table |
| Spell out abbreviations a recruiter might not know | Step 6: full name before any acronym |
| Write in Word, submit as PDF | Step 7 builds the .docx, then submits the PDF |
| No tables, columns, text boxes, images, headers or footers | Step 5 "ATS-safe structure" (the sample build script uses tab stops and paragraph borders only) |
| Left-aligned text, standard bullets, no underlines | Step 5, including the LinkedIn hyperlink |
| Body about 10 pt; at most two sizes, larger no more than 4 pt above body | Step 5 font sizes |
| Dates aligned consistently on the right; white space between sections | Step 5 right tab stop and spacing |
| Action verbs, never repeated; avoid "helped," "worked," "responsible for" | Step 6 wording rules |
| No personal pronouns, active voice | Step 6 |
| Present tense for current roles, past for previous ones | Step 6 |
| 1–4 bullets per entry, most of them on the most relevant experience | Step 3: bullet count follows relevance |
| One line per bullet (two at most), no periods, applied consistently | Step 6 length and punctuation |
| Accomplishments over duties, quantified, in XYZ form | Step 6 form and metrics rules |
| Leadership entries state team size and outcomes | Step 5, Leadership & Activities |
| Language proficiency must be accurate | `profile.md` standing rule (sample: Spanish "conversational") |
| Proofread for spelling, grammar and consistency | Step 7 line-by-line proofread |
| Use AI to refine a resume, not to write it from nothing | Every bullet comes from the candidate's own records; missing facts become `[MISSING: ...]` questions instead of generated text |

## Deliberate deviations (and why)

Following experts doesn't mean following them blindly. Every departure is written down so it is a decision, not drift:

| Guidance | Skill's choice | Reason |
|---|---|---|
| Fonts: Arial, Calibri, Cambria, Garamond or Georgia | Font is set in `profile.md` (default Palatino Linotype) | A classic serif sets the page apart visually and still parses cleanly in ATS, since text is extracted, not rendered |
| Name 18–24 pt | 16 pt by default, always the largest text | It frees one or two lines of body space on a full page; the "largest element" intent is kept |
| Section headers about 12 pt | Headers at body size, bold, all caps, with a rule | The rule and the caps already set headers apart; this saves vertical space |
| Ask someone for a "7 second review"; review social media; search your own name | Skipped in the skill, replaced by a reminder to match dates and titles with LinkedIn and Handshake | The skill produces a resume to submit immediately, and these are one-time human checks, not steps to repeat for each application |
| City and state optional, no street address | Location line set per candidate in `profile.md` | Some employers require a mailing address, so the candidate decides |
