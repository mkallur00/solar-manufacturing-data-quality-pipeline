# Solar Panel Manufacturing Data Quality Pipeline

## Project Overview
A beginner-level Python data engineering project that processes simulated solar panel manufacturing data, identifies invalid records, calculates quality metrics, and generates a JSON report.

This is an independent educational project, not an official First Solar project.

## Technologies
- Python 3
- CSV and JSON
- Git and GitHub

## Features
- Read manufacturing data from a CSV file.
- Detect missing and invalid values.
- Calculate passing and failing panel counts.
- Calculate average, minimum, and maximum quality scores.
- Handle empty datasets and invalid quality scores.
- Generate a JSON quality report.

## Sample Results
- Total Records: 8
- Valid Records: 6
- Invalid Records: 2
- Passing Panels: 4
- Failing Panels: 2
- Average Quality Score: 81.0

## How to Run
1. Install Python 3.
2. Open the project folder in a terminal.
3. Run `python3 main.py`.
4. View the results in `quality_report.json`.

## Project Files
- `main.py` — Python data processing pipeline.
- `manufacturing_data.csv` — Sample manufacturing data.
- `quality_report.json` — Generated quality report.