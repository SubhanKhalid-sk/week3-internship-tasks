import csv
import json
import os

csv_file = "data.csv"
json_file = "data.json"

if not os.path.exists(csv_file):
    with open(csv_file, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "age", "grade"])
        writer.writerow(["Ali", 20, "A"])
        writer.writerow(["Sara", 21, "B"])
        writer.writerow(["Ahmed", 19, "A"])

with open(csv_file, "r") as f:
    reader = csv.DictReader(f)
    data = list(reader)

with open(json_file, "w") as f:
    json.dump(data, f)

print("CSV converted to JSON successfully.")