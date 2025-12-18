# SHL Assessment Recommendation Engine

## Problem Statement
This project builds a simple assessment recommendation engine using SHL’s assessment catalogue.
It recommends assessments based on job level and required skills.

## Approach
Rule-based scoring:
- Skill match: +2 points per matching skill
- Job level match: +1 point

## Data Source
Manually created sample data using publicly available SHL assessment information.

## How to Run
python app.py

## Example
Input:
- Job Level: Entry
- Skills: Python, SQL, Problem Solving

Output:
Ranked list of suitable SHL assessments.

## Limitations
- Small catalogue
- No machine learning