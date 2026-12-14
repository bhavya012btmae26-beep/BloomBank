import csv
import io
from datetime import date
from decimal import Decimal, InvalidOperation


def load_statement(file):
    content = file.getvalue().decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(content))
    reader.fieldnames = [n.strip().lower() for n in reader.fieldnames or []]
    if not {"date", "description", "amount"} <= set(reader.fieldnames):
        raise ValueError("The file needs date, description and amount columns.")

    good, bad = [], []
    for number, row in enumerate(reader, start=1):
        try:
            day = date.fromisoformat((row["date"] or "").strip())
            paise = Decimal((row["amount"] or "").strip()) * 100
            text = (row["description"] or "").strip()
            if day > date.today() or not text:
                raise ValueError
            if not paise.is_finite() or paise == 0 or paise != int(paise):
                raise ValueError
            good.append({"date": day, "description": text, "amount_paise": int(paise)})
        except (ValueError, InvalidOperation):
            bad.append(number)
    return good, bad