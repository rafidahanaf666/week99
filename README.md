# Week 9 Homework: The Case of the Missing Festival Lanterns

## Student Info

Name: Rafid  
GitHub username: rafidahanaf666

---

## Summary

`analyze_lanterns` solves the problem of auditing festival lantern records against an expected checklist. It receives a set of expected lantern names, a log of (name, section) records, and a dictionary of correct sections. It processes the log in a single pass and returns a six-key report covering which lanterns were seen, missing, unexpected, duplicated, wrongly placed, and how many records appeared in each section.

---

## Approach

- First, I initialized empty sets for `seen_lanterns`, `seen_once`, and `duplicate_lanterns`, plus empty dicts for `count_by_section` and `wrong_section_lanterns`.
- During the loop over `lantern_log`, I added each name to `seen_lanterns` and `seen_once`; if a name was already in `seen_once`, it went into `duplicate_lanterns`.
- Still inside the loop, I incremented the section counter using `dict.get` with a default of 0.
- For wrong-section detection, I only checked lanterns that were in `expected_lanterns`, compared the actual section to `correct_sections`, and stored the first mismatch found.
- After the loop, I used set subtraction: `expected - seen` gives `missing_lanterns`, and `seen - expected` gives `unexpected_lanterns`.
- Finally, I returned all six values in a single dictionary.

---

## How I Used Dictionaries and Sets

1. **Sets** were used for `seen_lanterns`, `seen_once`, `duplicate_lanterns`, `missing_lanterns`, and `unexpected_lanterns` — membership checks in a set are O(1), which keeps the whole solution fast.
2. **Dictionaries** were used for `count_by_section` (section → count) and `wrong_section_lanterns` (lantern name → {expected, actual}) because each key maps to a value, not just a presence flag.
3. Using sets and dicts instead of lists avoids nested loops. With a list you would need to scan the whole list each time to check membership — O(n) per check. With a set, each check is O(1).

---

## Complexity

```text
Time complexity: O(n + m)
Space complexity: O(a + s)

Explanation:
  n = number of records in lantern_log
  m = number of expected lanterns (for the set-subtraction step at the end)
  a = number of distinct lantern names stored across the sets and dicts
  s = number of distinct sections stored in count_by_section

The main loop runs exactly once over lantern_log (O(n)).
Every operation inside the loop — set add, dict get, membership check — is O(1).
After the loop, two set subtractions each take O(m) in the worst case.
There are no nested loops.
```

---

## Edge-Case Checklist

- [x] Empty `lantern_log` — all sets and dicts come back empty; all expected lanterns are missing
- [x] Empty `expected_lanterns` — everything in the log becomes unexpected; nothing is missing
- [x] No missing lanterns — works correctly when all expected lanterns appear in the log
- [x] No unexpected lanterns — works correctly when the log contains only expected names
- [x] Duplicate lanterns — detected on the second occurrence; three or more still produces one entry
- [x] Wrong-section lanterns — only first wrong occurrence recorded per lantern
- [x] Unexpected lanterns ignored for wrong-section checking — `silver-fox` never appears in `wrong_section_lanterns`

Extra edge case considered:

```text
An expected lantern appears once in the correct section and once in a wrong section.
The wrong section should be recorded even though one appearance was correct,
because the duplicate check and wrong-section check are independent.
```

---

## Tests I Added

Four extra tests beyond the starter set:

```text
Test name: test_analyze_lanterns_all_present_and_correct
What it checks: All expected lanterns appear once in the right section — missing, unexpected, duplicate, and wrong_section should all be empty.
Why it matters: Confirms the happy path produces a clean report with no false positives.

Test name: test_analyze_lanterns_empty_log_nonempty_expected
What it checks: Log is empty but expected_lanterns has entries — all should be missing.
Why it matters: Catches bugs where missing_lanterns is computed before the loop runs.

Test name: test_analyze_lanterns_triple_duplicate
What it checks: A lantern appearing three times still produces exactly one entry in duplicate_lanterns.
Why it matters: Ensures the duplicate set does not grow incorrectly on the third or later occurrence.

Test name: test_analyze_lanterns_first_wrong_section_recorded
What it checks: When a lantern appears in two different wrong sections, only the first is stored.
Why it matters: Matches the brief's rule about recording the first wrong section found.
```

---

## How to Run the Tests

```bash
pytest -q
```

Final result: 9 passed in 0.03s

---

## Assistance and Sources

```text
AI used? Y
What it helped with: Structuring the single-pass loop and reviewing edge-case coverage.
Other sources used: Python docs — dict.get, set operations (difference, union)
```

---

## Submission Self-Check

- [x] I completed `analyze_lanterns` in `src/challenges.py`.
- [x] I added at least one meaningful test of my own.
- [x] `pytest -q` passes.
- [x] I completed this README.
- [x] I pushed my latest work to GitHub.