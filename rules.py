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