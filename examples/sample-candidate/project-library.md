# Project Library — Riley M. Okafor (FICTIONAL SAMPLE)

Each record: dates, location, tags, STAR facts, and an XYZ bullet bank. Bullets may only be used as written or trimmed; never add facts.

## P1. Battery Module Thermal Test Rig — Lakeshore Solar Car Team
- Dates: Jan 2026 – Apr 2026 · Port Haven, MI
- Tags: test fixture, data acquisition, Python, sensors, thermal, validation, test plan
- S: Battery modules overheated in summer testing; no repeatable way to compare cooling layouts.
- T: Build a bench rig to measure cell temperatures under a controlled discharge.
- A: Designed rig in SolidWorks; wired 24 thermocouples to an Arduino logger; wrote Python scripts to clean and plot runs; wrote a 6-step test procedure.
- R: Ran 18 tests across 3 cooling layouts; chosen layout cut peak cell temperature spread from 9.1 °C to 3.4 °C. Procedure adopted by team for 2026 season.
- Bullets:
  - Reduced peak cell temperature spread 63% (9.1 °C to 3.4 °C) by building a 24-thermocouple test rig and comparing 3 cooling layouts over 18 runs
  - Automated test data cleanup and plotting for 18 runs by writing Python (pandas, Matplotlib) scripts, cutting analysis time from 2 hours to 10 minutes per run
  - Standardized battery validation for a 40-member team by authoring a 6-step test procedure adopted for the 2026 season

## P2. Wind Tunnel Drag Study — Design of Experiments course
- Dates: Sep 2025 – Dec 2025 · Port Haven, MI
- Tags: DOE, statistics, MATLAB, aerodynamics, data analysis
- A/R: 2^3 full factorial on fairing shape, ride height and yaw; 24 runs; ANOVA in MATLAB identified ride height as dominant factor (p < 0.01); recommended fairing cut drag coefficient 11%.
- Bullets:
  - Identified ride height as the dominant drag factor (p < 0.01) by running a 24-run full-factorial DOE and ANOVA in MATLAB
  - Lowered predicted drag coefficient 11% by recommending a fairing geometry from regression results

## P3. Assembly Fixture Redesign — Brightline Components internship project
- Dates: Jun 2026 – Aug 2026 · Grand Ledge, MI
- Tags: fixture design, SolidWorks, GD&T, manufacturing, 3D printing, root cause
- A/R: Redesigned a bracket-assembly fixture in SolidWorks with GD&T callouts; printed 3 FDM prototypes; misalignment scrap fell from 4.2% to 1.1% over 6 weeks.
- Bullets:
  - Cut misalignment scrap from 4.2% to 1.1% over 6 weeks by redesigning an assembly fixture in SolidWorks with GD&T callouts
  - Validated fixture fit in 3 iterations by printing FDM prototypes before machining

## P4. Predictive Maintenance Model — Data Science minor project
- Dates: Jan 2025 – May 2025 · Port Haven, MI
- Tags: Python, machine learning, scikit-learn, data analysis, sensors
- A/R: Random-forest classifier on a public pump vibration dataset (52,000 rows); 91% recall on failure class.
- Bullets:
  - Flagged pump failures with 91% recall by training a random-forest classifier in scikit-learn on 52,000 vibration records

## P5. Pick-and-Place Gripper — Intro to Mechatronics
- Dates: Sep 2024 – Dec 2024 · Port Haven, MI
- Tags: Arduino, C++, robotics, prototyping
- A/R: Servo gripper with force-sensing resistor; 47 of 50 pick trials succeeded.
- Bullets:
  - Achieved 94% pick success over 50 trials by programming force-feedback grip control in C++ on an Arduino
