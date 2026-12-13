import csv
import json
from pathlib import Path

csv_path = Path(__file__).parent / "manufacturing_data.csv"
valid_records = []
invalid_records = []

with open(csv_path, "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row)
        if row["temperature"] == "" or row["quality_score"] == "":
            print("Missing temperature or quality score")
            invalid_records.append(row)
        else:
            valid_records.append(row)
print("Valid Records:", len(valid_records))
print("Invalid Records:", len(invalid_records))
pass_count = 0
fail_count = 0

Create_scores = []
for row in valid_records:
    try:
        score = int(row["quality_score"])
    except ValueError:
        print("Invalid quality score for panel:", row["panel_id"])
        invalid_records.append(row)
        continue

    Create_scores.append(score)
    print("Panel:", row["panel_id"], "Score:", score)
    if score >= 80:
        pass_count += 1
    else:
        fail_count += 1
print("Pass Count:", pass_count)
print("Fail Count:", fail_count)
for row in invalid_records:
    print("Invalid Panel:", row["panel_id"], "Temperature:", row["temperature"], "Quality Score:", row["quality_score"])
print("Processing complete.")
if len(Create_scores) > 0:
    average_score = sum(Create_scores) / len(Create_scores)
    minimum_score = min(Create_scores)
    maximum_score = max(Create_scores)
else:
    average_score = None
    minimum_score = None
    maximum_score = None
print("Average Quality Score:", average_score)
print("Total Valid Scores:", len(Create_scores))
print("Minimum Quality Score:", minimum_score)
print("Maximum Quality Score:", maximum_score)
report = {
    "total_records": len(Create_scores) + len(invalid_records),
    "valid_records": len(Create_scores),
    "invalid_records": len(invalid_records),
    "pass_count": pass_count,
    "fail_count": fail_count,
    "average_quality_score": average_score,
    "minimum_quality_score": minimum_score,
    "maximum_quality_score": maximum_score
}
print("Report:", report)
json_path = Path(__file__).parent / "quality_report.json"
with open(json_path, "w") as json_file:
    json.dump(report, json_file, indent=4)
print("JSON report saved successfully to:", json_path)