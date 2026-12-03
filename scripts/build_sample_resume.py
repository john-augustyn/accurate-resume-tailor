"""Build the sample one-page resume for the FICTIONAL candidate Riley M. Okafor.

This is the kind of .docx the skill produces in Step 7, written out as a script so the
layout rules (right tab stops, border rules, no tables, no underlines) are easy to see.

Usage:
    python scripts/build_sample_resume.py
    soffice --headless --convert-to pdf --outdir examples/sample-output examples/sample-output/*.docx
"""
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt

FONT = "Palatino Linotype"
BODY = Pt(10)
TEXT_WIDTH = Inches(7.5)  # 8.5" page minus two 0.5" margins
OUT = Path(__file__).resolve().parent.parent / "examples" / "sample-output"


def set_font(run, size=BODY, bold=False, italic=False):
    run.font.name = FONT
    run.font.size = size
    run.bold = bold
    run.italic = italic
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(attr), FONT)


def para(doc, space_after=0, space_before=0, align=None):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_after = Pt(space_after)
    pf.space_before = Pt(space_before)
    pf.line_spacing = 1.0
    if align is not None:
        p.alignment = align
    return p


def bottom_rule(p):
    ppr = p._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    for k, v in {"w:val": "single", "w:sz": "6", "w:space": "1", "w:color": "000000"}.items():
        bottom.set(qn(k), v)
    bdr.append(bottom)
    ppr.append(bdr)


def section(doc, title):
    p = para(doc, space_before=6, space_after=2)
    set_font(p.add_run(title.upper()), bold=True)
    bottom_rule(p)


def two_part(doc, left, right, bold=False, italic=False, space_before=0):
    """Left text, then a right-aligned tab stop at the right margin for City, ST or dates."""
    p = para(doc, space_before=space_before)
    p.paragraph_format.tab_stops.add_tab_stop(TEXT_WIDTH, WD_TAB_ALIGNMENT.RIGHT)
    set_font(p.add_run(left), bold=bold, italic=italic)
    set_font(p.add_run("\t" + right))
    return p


def entry(doc, name, place, title, dates, bullets=(), first=False):
    two_part(doc, name, place, bold=True, space_before=0 if first else 5)
    two_part(doc, title, dates, italic=True)
    for b in bullets:
        p = para(doc)
        pf = p.paragraph_format
        pf.left_indent = Inches(0.25)
        pf.first_line_indent = Inches(-0.15)
        set_font(p.add_run("•  " + b))


def hyperlink(p, text, url):
    r_id = p.part.relate_to(
        url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True
    )
    link = OxmlElement("w:hyperlink")
    link.set(qn("r:id"), r_id)
    run = p.add_run(text)
    set_font(run)
    run.font.underline = False  # no underlines anywhere, including the link
    link.append(run._element)
    p._p.append(link)


def build():
    doc = Document()
    s = doc.sections[0]
    s.page_width, s.page_height = Inches(8.5), Inches(11)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(s, side, Inches(0.5))
    normal = doc.styles["Normal"]
    normal.font.name, normal.font.size = FONT, BODY

    # Header
    p = para(doc, align=WD_ALIGN_PARAGRAPH.CENTER)
    set_font(p.add_run("Riley M. Okafor"), size=Pt(16), bold=True)
    p = para(doc, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
    set_font(p.add_run("riley.okafor@example.edu | (555) 010-2468 | "))
    hyperlink(p, "linkedin.com/in/example-riley-okafor", "https://www.linkedin.com/in/example-riley-okafor/")
    set_font(p.add_run(" | Port Haven, MI"))

    section(doc, "Education")
    two_part(doc, "Lakeshore State University", "Port Haven, MI", bold=True)
    two_part(doc, "B.S. Mechanical Engineering; Minor in Data Science", "Anticipated May 2028", italic=True)
    p = para(doc)
    set_font(p.add_run("GPA: 3.62/4.00 | Hayden Scholars Program (top 4% of incoming class) | Dean's List (5 semesters)"))
    p = para(doc)
    set_font(p.add_run("Relevant Coursework: "), bold=True)
    set_font(p.add_run("Mechanical Measurements, Design of Experiments, Statistics for Engineers, Numerical Methods"))
    two_part(doc, "Summer Engineering Program", "Valencia, Spain", bold=True, space_before=5)
    two_part(doc, "Study abroad", "Jun 2026 – Jul 2026", italic=True)

    section(doc, "Test Engineering Projects")
    entry(doc, "Battery Module Thermal Test Rig, Lakeshore Solar Car Team", "Port Haven, MI",
          "Test rig designer", "Jan 2026 – Apr 2026", [
              "Reduced peak cell temperature spread 63% (9.1 °C to 3.4 °C) by building a 24-thermocouple test "
              "rig and comparing 3 cooling layouts over 18 runs",
              "Automated data cleanup and plotting for 18 test runs with Python (pandas, Matplotlib), cutting "
              "analysis time from 2 hours to 10 minutes per run",
              "Standardized battery validation for a 40-member team by authoring a 6-step test procedure, "
              "adopted for 2026",
          ], first=True)
    entry(doc, "Wind Tunnel Drag Study, Design of Experiments", "Port Haven, MI",
          "Course project", "Sep 2025 – Dec 2025", [
              "Identified ride height as the dominant drag factor (p < 0.01) via a 24-run full-factorial "
              "DOE and MATLAB ANOVA",
              "Lowered predicted drag coefficient 11% by recommending a fairing geometry from regression results",
          ])
    entry(doc, "Predictive Maintenance Model, Data Science Minor", "Port Haven, MI",
          "Course project", "Jan 2025 – May 2025", [
              "Flagged pump failures with 91% recall by training a random-forest classifier in scikit-learn "
              "on 52,000 vibration records",
          ])

    section(doc, "Experience")
    entry(doc, "Brightline Components", "Grand Ledge, MI",
          "Manufacturing Engineering Intern", "Jun 2026 – Aug 2026", [
              "Cut misalignment scrap from 4.2% to 1.1% over 6 weeks by redesigning an assembly fixture in "
              "SolidWorks with GD&T callouts and 3 FDM prototype iterations",
              "Traced a recurring torque failure to a worn socket via a 5 Whys and fishbone review "
              "with a 5-person operator and quality team",
              "Tracked line stability on 3 critical dimensions by building statistical process control charts "
              "in Python, reviewed weekly with the shift supervisor",
          ], first=True)
    entry(doc, "Lakeshore State University Materials Lab", "Port Haven, MI",
          "Lab Assistant: prepare tensile and strain-gauge setups for 60 students weekly", "Sep 2025 – Present")

    section(doc, "Leadership & Activities")
    entry(doc, "Lakeshore Solar Car Team", "Port Haven, MI",
          "Testing Subteam Lead", "Sep 2025 – Present", [
              "Direct 6 members planning and running bench and track tests for a 40-member team",
              "Benchmarked 3 telemetry options against team-defined requirements to guide the 2027 build",
          ], first=True)
    entry(doc, "Engineering Peer Mentors", "Port Haven, MI",
          "Peer Mentor: coach 8 first-year engineering students through weekly check-ins", "Aug 2025 – Present")

    section(doc, "Skills & Interests")
    for label, text in [
        ("Test & Measurement: ", "Thermocouples, load cells, strain gauges, Arduino data logging, LabVIEW (working knowledge)"),
        ("Analysis: ", "Python (pandas, NumPy, Matplotlib, scikit-learn), MATLAB, Design of Experiments, ANOVA, SPC"),
        ("Design & Quality: ", "SolidWorks, GD&T (ASME Y14.5), FDM 3D printing, root cause analysis (5 Whys, fishbone)"),
        ("Communication: ", "Test procedures, work instructions, cross-functional reviews; Spanish (conversational)"),
        ("Interests: ", "Data visualization, community robotics outreach, restoring vintage bicycles, trail running"),
    ]:
        p = para(doc)
        set_font(p.add_run(label), bold=True)
        set_font(p.add_run(text))

    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / "Riley_Okafor_Resume_Northwind_Test_Engineering_Intern.docx"
    doc.save(path)
    print(path)


if __name__ == "__main__":
    build()
