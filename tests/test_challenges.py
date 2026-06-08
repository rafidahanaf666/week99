"""Tests for Week 9 Homework: The Case of the Missing Festival Lanterns.

Run with:
    pytest -q
"""

from src.challenges import analyze_lanterns


# ── Starter tests ─────────────────────────────────────────────────────────────

def test_analyze_lanterns_full_starter_data() -> None:
    expected_lanterns = {
        "river-dragon",
        "blue-crane",
        "moon-rabbit",
        "gold-tiger",
        "white-lotus",
        "red-kite",
    }
    lantern_log = [
        ("river-dragon", "North Gate"),
        ("blue-crane", "River Walk"),
        ("moon-rabbit", "River Walk"),
        ("river-dragon", "North Gate"),
        ("gold-tiger", "Market Street"),
        ("silver-fox", "Market Street"),
        ("red-kite", "South Bridge"),
    ]
    correct_sections = {
        "river-dragon": "North Gate",
        "blue-crane": "River Walk",
        "moon-rabbit": "River Walk",
        "gold-tiger": "Market Street",
        "white-lotus": "Temple Road",
        "red-kite": "Temple Road",
    }

    result = analyze_lanterns(expected_lanterns, lantern_log, correct_sections)

    assert result["seen_lanterns"] == {
        "river-dragon", "blue-crane", "moon-rabbit",
        "gold-tiger", "silver-fox", "red-kite",
    }
    assert result["missing_lanterns"] == {"white-lotus"}
    assert result["unexpected_lanterns"] == {"silver-fox"}
    assert result["duplicate_lanterns"] == {"river-dragon"}
    assert result["count_by_section"] == {
        "North Gate": 2,
        "River Walk": 2,
        "Market Street": 2,
        "South Bridge": 1,
    }
    assert result["wrong_section_lanterns"] == {
        "red-kite": {
            "expected": "Temple Road",
            "actual": "South Bridge",
        }
    }


def test_analyze_lanterns_empty_input() -> None:
    result = analyze_lanterns(set(), [], {})

    assert result["seen_lanterns"] == set()
    assert result["missing_lanterns"] == set()
    assert result["unexpected_lanterns"] == set()
    assert result["duplicate_lanterns"] == set()
    assert result["count_by_section"] == {}
    assert result["wrong_section_lanterns"] == {}


def test_analyze_lanterns_detects_duplicate_lanterns() -> None:
    expected_lanterns = {"moon-rabbit"}
    lantern_log = [
        ("moon-rabbit", "River Walk"),
        ("moon-rabbit", "River Walk"),
    ]
    correct_sections = {"moon-rabbit": "River Walk"}

    result = analyze_lanterns(expected_lanterns, lantern_log, correct_sections)

    assert result["duplicate_lanterns"] == {"moon-rabbit"}


def test_analyze_lanterns_detects_wrong_section() -> None:
    expected_lanterns = {"red-kite"}
    lantern_log = [("red-kite", "South Bridge")]
    correct_sections = {"red-kite": "Temple Road"}

    result = analyze_lanterns(expected_lanterns, lantern_log, correct_sections)

    assert result["wrong_section_lanterns"] == {
        "red-kite": {"expected": "Temple Road", "actual": "South Bridge"}
    }


def test_analyze_lanterns_ignores_unexpected_lantern_for_wrong_section() -> None:
    expected_lanterns = {"red-kite"}
    lantern_log = [("silver-fox", "Market Street")]
    correct_sections = {"red-kite": "Temple Road"}

    result = analyze_lanterns(expected_lanterns, lantern_log, correct_sections)

    assert result["unexpected_lanterns"] == {"silver-fox"}
    assert result["wrong_section_lanterns"] == {}


# ── Extra tests ───────────────────────────────────────────────────────────────

def test_analyze_lanterns_all_present_and_correct() -> None:
    """All expected lanterns appear exactly once in the correct section."""
    expected_lanterns = {"blue-crane", "gold-tiger"}
    lantern_log = [
        ("blue-crane", "River Walk"),
        ("gold-tiger", "Market Street"),
    ]
    correct_sections = {
        "blue-crane": "River Walk",
        "gold-tiger": "Market Street",
    }

    result = analyze_lanterns(expected_lanterns, lantern_log, correct_sections)

    assert result["missing_lanterns"] == set()
    assert result["unexpected_lanterns"] == set()
    assert result["duplicate_lanterns"] == set()
    assert result["wrong_section_lanterns"] == {}


def test_analyze_lanterns_empty_log_nonempty_expected() -> None:
    """Log is empty but expected_lanterns has entries — all are missing."""
    expected_lanterns = {"white-lotus", "gold-tiger"}
    lantern_log: list[tuple[str, str]] = []
    correct_sections = {
        "white-lotus": "Temple Road",
        "gold-tiger": "Market Street",
    }

    result = analyze_lanterns(expected_lanterns, lantern_log, correct_sections)

    assert result["missing_lanterns"] == {"white-lotus", "gold-tiger"}
    assert result["seen_lanterns"] == set()


def test_analyze_lanterns_triple_duplicate() -> None:
    """A lantern appearing three times is still just one entry in duplicates."""
    expected_lanterns = {"moon-rabbit"}
    lantern_log = [
        ("moon-rabbit", "River Walk"),
        ("moon-rabbit", "River Walk"),
        ("moon-rabbit", "River Walk"),
    ]
    correct_sections = {"moon-rabbit": "River Walk"}

    result = analyze_lanterns(expected_lanterns, lantern_log, correct_sections)

    assert result["duplicate_lanterns"] == {"moon-rabbit"}
    assert result["count_by_section"] == {"River Walk": 3}


def test_analyze_lanterns_first_wrong_section_recorded() -> None:
    """When an expected lantern appears in two wrong sections, the first is recorded."""
    expected_lanterns = {"red-kite"}
    lantern_log = [
        ("red-kite", "South Bridge"),
        ("red-kite", "North Gate"),
    ]
    correct_sections = {"red-kite": "Temple Road"}

    result = analyze_lanterns(expected_lanterns, lantern_log, correct_sections)

    assert result["wrong_section_lanterns"]["red-kite"]["actual"] == "South Bridge"
    assert result["duplicate_lanterns"] == {"red-kite"}