from datetime import date

import rules

percent = rules.progress_percent(500000, 5000000)
print(percent)
print(rules.plant_stage(percent))
print(rules.points(percent))
print(rules.streak(["2026-10-05", "2026-11-20", "2026-12-14"], date(2026, 12, 14)))