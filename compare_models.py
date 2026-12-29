import csv

import categorizer
from classifier import NaiveBayes


def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        return [
            (r["description"], float(r["amount"]), r["true_category"])
            for r in csv.DictReader(f)
        ]


train_rows = load("data/more_rows.csv") + load("data/extra_train.csv")
test_rows = load("data/labeled_rows.csv")

model = NaiveBayes()
model.train(train_rows)

for name, predict in [
    ("Keyword rules", categorizer.categorize),
    ("Naive Bayes", model.predict),
]:
    wrong = [(d, t, predict(d, a)) for d, a, t in test_rows if predict(d, a) != t]
    correct = len(test_rows) - len(wrong)
    print(f"{name}: {correct}/{len(test_rows)} = {correct / len(test_rows):.1%}")
    for d, t, p in wrong:
        print(f"    {d} | true {t} | predicted {p}")