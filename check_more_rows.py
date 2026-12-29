import csv

import categorizer

with open("data/more_rows.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

mistakes = []
for row in rows:
    predicted = categorizer.categorize(row["description"], float(row["amount"]))
    if predicted != row["true_category"]:
        mistakes.append((row["description"], row["true_category"], predicted))

correct = len(rows) - len(mistakes)
print(f"Correct: {correct}/{len(rows)} = {correct / len(rows):.1%}")
print("Mistakes (description | true | predicted):")
for description, true, predicted in mistakes:
    print(f"  {description} | {true} | {predicted}")