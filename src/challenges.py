"""Week 9 Homework: The Case of the Missing Festival Lanterns."""

from __future__ import annotations

EXPECTED_LANTERNS: set[str] = {
    "river-dragon",
    "blue-crane",
    "moon-rabbit",
    "gold-tiger",
    "white-lotus",
    "red-kite",
}

LANTERN_LOG: list[tuple[str, str]] = [
    ("river-dragon", "North Gate"),
    ("blue-crane", "River Walk"),
    ("moon-rabbit", "River Walk"),
    ("river-dragon", "North Gate"),
    ("gold-tiger", "Market Street"),
    ("silver-fox", "Market Street"),
    ("red-kite", "South Bridge"),
]

CORRECT_SECTIONS: dict[str, str] = {
    "river-dragon": "North Gate",
    "blue-crane": "River Walk",
    "moon-rabbit": "River Walk",
    "gold-tiger": "Market Street",
    "white-lotus": "Temple Road",
    "red-kite": "Temple Road",
}


def analyze_lanterns(
    expected_lanterns: set[str],
    lantern_log: list[tuple[str, str]],
    correct_sections: dict[str, str],
) -> dict[str, object]:
    """
    Analyze festival lantern records and return a report dictionary.

    Returns a dict with six keys:
        seen_lanterns       - set of all lantern names found in the log
        missing_lanterns    - set of expected lanterns not found in the log
        unexpected_lanterns - set of lanterns in the log but not expected
        duplicate_lanterns  - set of lanterns that appeared more than once
        count_by_section    - dict mapping section name to record count
        wrong_section_lanterns - dict of expected lanterns found in the wrong section
    """
    seen_lanterns: set[str] = set()
    seen_once: set[str] = set()
    duplicate_lanterns: set[str] = set()
    count_by_section: dict[str, int] = {}
    wrong_section_lanterns: dict[str, dict[str, str]] = {}

    for lantern_name, actual_section in lantern_log:
        # Track seen and duplicates
        if lantern_name in seen_once:
            duplicate_lanterns.add(lantern_name)
        else:
            seen_once.add(lantern_name)
        seen_lanterns.add(lantern_name)

        # Count by section
        count_by_section[actual_section] = count_by_section.get(actual_section, 0) + 1

        # Check wrong section — only for expected lanterns, first wrong occurrence only
        if lantern_name in expected_lanterns:
            expected_section = correct_sections.get(lantern_name)
            if (
                expected_section
                and actual_section != expected_section
                and lantern_name not in wrong_section_lanterns
            ):
                wrong_section_lanterns[lantern_name] = {
                    "expected": expected_section,
                    "actual": actual_section,
                }

    missing_lanterns: set[str] = expected_lanterns - seen_lanterns
    unexpected_lanterns: set[str] = seen_lanterns - expected_lanterns

    return {
        "seen_lanterns": seen_lanterns,
        "missing_lanterns": missing_lanterns,
        "unexpected_lanterns": unexpected_lanterns,
        "duplicate_lanterns": duplicate_lanterns,
        "count_by_section": count_by_section,
        "wrong_section_lanterns": wrong_section_lanterns,
    }


if __name__ == "__main__":
    report = analyze_lanterns(EXPECTED_LANTERNS, LANTERN_LOG, CORRECT_SECTIONS)
    for key, value in report.items():
        print(f"{key}: {value}")