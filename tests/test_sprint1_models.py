"""Guards the arithmetic behind the Sprint 1 documents (cost model, ROI, matrix)."""
import importlib.util
import pathlib

spec = importlib.util.spec_from_file_location(
    "m", pathlib.Path(__file__).resolve().parents[1] / "scripts/sprint1_models.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def test_weights_sum_to_100():
    for w in m.WEIGHT_SETS.values():
        assert sum(w.values()) == 100


def test_scores_use_the_1_to_5_scale():
    assert all(v in range(1, 6) for row in m.SCORES.values() for v in row)


def test_agreed_totals_match_the_matrix_doc():
    t = m.totals(m.WEIGHTS)
    assert (round(t["A"], 2), round(t["B"], 2), round(t["C"], 2)) == (3.8, 4.0, 2.9)


def test_minutes_never_beat_review_time_or_exceed_baseline():
    for o in "ABC":
        assert 9 <= m.minutes(o) <= m.BASELINE_MIN


def test_day2_quiz_net_time_saved():
    # Day 2 quiz 6: 22 min -> 8 min gathering + 4 min review, 1,200 breaks: 200 hours a day
    assert (22 - (8 + 4)) * 1200 / 60 == 200
