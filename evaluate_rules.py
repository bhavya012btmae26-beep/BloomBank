import csv
from categorizer import categorize

total = 0
correct = 0
mistakes = []

with open("data/labeled_rows.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        predicted = categorize(row["description"], float(row["amount"]))
        total += 1
        if predicted == row["true_category"]:
            correct += 1
        else:
            mistakes.append((row["description"], row["true_category"], predicted))

print(f"Correct: {correct}/{total} = {correct / total:.1%}")
print()
print("Mistakes (description | true | predicted):")
for description, true, predicted in mistakes:
    print(f"  {description} | {true} | {predicted}")