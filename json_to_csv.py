import json
import csv
from pathlib import Path

input_file = "cleaned_sarcasm_headlines.jsonl"
output_file = "cleaned_sarcasm_headlines.csv"

input_path = Path(input_file)
output_file = Path(output_file)

#Read 
rows = []

with open(input_path, "r", encoding="utf-8") as f:
    for line_num, line in enumerate(f, start=1):
        line = line.strip()

        row = json.loads(line)
        rows.append(row)

fieldnames = set()
for row in rows:
    fieldnames.update(row.keys())
fieldnames = list(fieldnames)

#Write
with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)