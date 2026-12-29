import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import rules


def test_progress_percent_basic():
    assert rules.progress_percent(500000, 5000000) == 10


def test_progress_percent_rounds_down():
    assert rules.progress_percent(999, 1000) == 99


def test_progress_percent_caps_at_100():
    assert rules.progress_percent(6000000, 5000000) == 100


def test_progress_percent_never_negative():
    assert rules.progress_percent(-500, 1000) == 0


def test_plant_stage_boundaries():
    assert rules.plant_stage(0)[1] == "Seed"
    assert rules.plant_stage(1)[1] == "Sprout"
    assert rules.plant_stage(24)[1] == "Sprout"
    assert rules.plant_stage(25)[1] == "Sapling"
    assert rules.plant_stage(49)[1] == "Sapling"
    assert rules.plant_stage(50)[1] == "Tree"
    assert rules.plant_stage(99)[1] == "Tree"
    assert rules.plant_stage(100)[1] == "Full bloom"


def test_points():
    assert rules.points(10) == 100
    assert rules.points(0) == 0


def test_streak_counts_consecutive_months():
    dates = ["2026-10-05", "2026-11-20", "2026-12-14"]
    assert rules.streak(dates, date(2026, 12, 14)) == 3


def test_streak_resets_after_a_gap():
    dates = ["2026-08-05", "2026-11-20", "2026-12-14"]
    assert rules.streak(dates, date(2026, 12, 14)) == 2


def test_streak_survives_unfinished_current_month():
    assert rules.streak(["2026-11-20"], date(2026, 12, 3)) == 1


def test_streak_with_no_deposits():
    assert rules.streak([], date(2026, 12, 14)) == 0


def test_is_wilted_after_two_missed_months():
    assert rules.is_wilted(["2026-09-01"], date(2026, 12, 14)) is True


def test_is_not_wilted_with_recent_deposit():
    assert rules.is_wilted(["2026-11-20"], date(2026, 12, 14)) is False


def test_new_goal_is_not_wilted():
    assert rules.is_wilted([], date(2026, 12, 14)) is False


def test_suggest_split_adds_up_exactly():
    goals = [
        {"id": 1, "target_paise": 1000000, "saved_paise": 250000, "deadline": "2027-03-01"},
        {"id": 2, "target_paise": 2000000, "saved_paise": 0, "deadline": "2027-06-01"},
    ]
    split = rules.suggest_split(400000, goals, date(2026, 12, 14))
    assert sum(split.values()) == 400000


def test_suggest_split_skips_finished_goals():
    goals = [
        {"id": 1, "target_paise": 100000, "saved_paise": 100000, "deadline": "2027-03-01"},
        {"id": 2, "target_paise": 2000000, "saved_paise": 0, "deadline": "2027-06-01"},
    ]
    split = rules.suggest_split(400000, goals, date(2026, 12, 14))
    assert 1 not in split


def test_monthly_needed_rounds_up():
    goal = {"target_paise": 1000000, "saved_paise": 500000, "deadline": "2027-05-14"}
    assert rules.monthly_needed(goal, date(2026, 12, 14)) == 100000


def test_monthly_needed_zero_when_finished():
    goal = {"target_paise": 1000, "saved_paise": 1000, "deadline": "2027-05-14"}
    assert rules.monthly_needed(goal, date(2026, 12, 14)) == 0



def test_suggest_split_with_no_unfinished_goals():
    goals = [
        {"id": 1, "target_paise": 100000, "saved_paise": 100000, "deadline": "2027-03-01"},
    ]
    assert rules.suggest_split(400000, goals, date(2026, 12, 14)) == {}


def test_suggest_split_with_zero_amount():
    goals = [
        {"id": 1, "target_paise": 100000, "saved_paise": 0, "deadline": "2027-03-01"},
    ]
    assert rules.suggest_split(0, goals, date(2026, 12, 14)) == {}