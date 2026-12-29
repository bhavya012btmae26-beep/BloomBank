from datetime import date
def progress_percent(saved_paise, target_paise):
    return max(0, min(saved_paise * 100 // target_paise, 100))


def plant_stage(percent):
    if percent >= 100:
        return "🌸", "Full bloom"
    if percent >= 50:
        return "🌳", "Tree"
    if percent >= 25:
        return "🌿", "Sapling"
    if percent >= 1:
        return "🌱", "Sprout"
    return "🌰", "Seed"


def points(percent):
    return percent * 10


def streak(deposit_dates, today):
    months = {int(d[:4]) * 12 + int(d[5:7]) for d in deposit_dates}
    month = today.year * 12 + today.month
    if month not in months:
        month -= 1  # this month isn't over yet
    count = 0
    while month in months:
        count += 1
        month -= 1
    return count
def suggest_split(amount_paise, goals, today):
    remaining, weights = {}, {}
    for goal in goals:
        left = goal["target_paise"] - goal["saved_paise"]
        if left > 0:
            end = date.fromisoformat(goal["deadline"])
            months = max(1, (end.year - today.year) * 12 + end.month - today.month)
            remaining[goal["id"]] = left
            weights[goal["id"]] = left / months

    total = sum(weights.values())
    if total == 0 or amount_paise <= 0:
        return {}
    split = {
        i: min(int(amount_paise * w / total), remaining[i])
        for i, w in weights.items()
    }
    spare = amount_paise - sum(split.values())
    for i in split:
        extra = min(spare, remaining[i] - split[i])
        split[i] += extra
        spare -= extra
    return split

def is_wilted(deposit_dates, today):
    """A plant wilts if there was no deposit last month or this month."""
    if not deposit_dates:
        return False  # a brand-new goal hasn't missed anything yet
    months = {int(d[:4]) * 12 + int(d[5:7]) for d in deposit_dates}
    this_month = today.year * 12 + today.month
    return this_month not in months and this_month - 1 not in months

def badges(percent, streak_months, has_deposit):
    earned = []
    if has_deposit:
        earned.append("🌱 First deposit")
    if streak_months >= 3:
        earned.append("🔥 3-month streak")
    if percent >= 100:
        earned.append("🏅 Goal reached")
    return earned



def months_left(deadline, today):
    end = date.fromisoformat(deadline)
    return max(1, (end.year - today.year) * 12 + end.month - today.month)


def monthly_needed(goal, today):
    left = goal["target_paise"] - goal["saved_paise"]
    if left <= 0:
        return 0
    return -(-left // months_left(goal["deadline"], today))  # rounds up


def expected_finish(goal, deposit_dates, today):
    left = goal["target_paise"] - goal["saved_paise"]
    if left <= 0 or not deposit_dates or goal["saved_paise"] <= 0:
        return None
    first = min(deposit_dates)
    active = (today.year * 12 + today.month) - (int(first[:4]) * 12 + int(first[5:7])) + 1
    pace = goal["saved_paise"] // max(1, active)  # average saved per month
    if pace <= 0:
        return None
    n = -(-left // pace)
    year, month = divmod(today.year * 12 + today.month - 1 + n, 12)
    return date(year, month + 1, 1)