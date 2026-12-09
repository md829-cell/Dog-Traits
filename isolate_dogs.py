import csv

with open("Austin_Animal_Center_Outcomes_(10_01_2013_to_05_05_2025)_20261208.csv", "r", encoding="utf-8-sig", newline="") as source:
    reader = csv.DictReader(source)

    with open("Austin_Animal_Center_Dog_Outcomes.csv", "w", encoding="utf-8", newline="") as destination:
        writer = csv.DictWriter(destination, fieldnames=reader.fieldnames)
        writer.writeheader()

        for row in reader:
            if (row.get("Animal Type") or "").strip().lower() == "dog":
                writer.writerow(row)
