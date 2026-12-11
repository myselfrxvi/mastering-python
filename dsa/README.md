# DSA Learning Hub (Python)

Your dedicated home for learning Data Structures & Algorithms step by step from scratch.

## Folder Structure

- `lessons/` — Interactive beginner-to-advanced lessons with hands-on exercises and self-tests.
- `practice/` — Pattern drills organized by phase and level (`O(N)` mechanics, sliding windows, etc.).
- `docs/` — Reference roadmaps and pattern guides:
  - [DSA Zero-to-Hero Roadmap](docs/DSA_ZERO_TO_HERO_ROADMAP.md)
  - [40-Pattern Master Sheet](docs/DSA_40_PATTERN_MASTER_SHEET.md)

## Lesson Tracker

### Module 01: Arrays, Lists & Big-O Basics
- [x] `lessons/01_arrays_and_lists/01_find_max.py` — Linear scan (`O(N)`) and tracking the best value seen so far.
- [x] `lessons/01_arrays_and_lists/02_reverse_in_place.py` — Two pointers (`left` & `right`) to reverse a list in `O(1)` extra space.

### Module 02: Hash Sets & Dictionaries (Trading Space for Speed)
- [x] `lessons/02_hash_sets_and_dicts/01_contains_duplicate.py` — Using a `set` for `O(1)` lookups to turn `O(N^2)` into `O(N)`.
- [x] `lessons/02_hash_sets_and_dicts/02_two_sum.py` — Using a `dict` (`value -> index`) to find a matching pair in `O(N)` time.
- [ ] `lessons/02_hash_sets_and_dicts/03_valid_anagram.py` — Using a `dict` as a frequency counter (`O(N)` time).

## How to Run an Exercise

```powershell
python dsa/lessons/01_arrays_and_lists/01_find_max.py
```
