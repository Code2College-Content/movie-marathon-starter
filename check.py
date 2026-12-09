# Run this any time: python check.py
# It runs your functions and tells you which levels work. You don't need to
# read or change this file. We run our own copy when we look at your code.
import copy
import traceback

import theater as student
from data import CHART, EVENTS, SHOWS

SMALL = ['OOOO', 'XOOX', 'OOOO', 'OXXO']
FULL = ['XXX', 'XOX']
BACK_TIE = ['OOO', 'XXX', 'OOO']
LEFT_TIE = ['OOOXOOO']
MORE_EVENTS = [('book', 'Gus', 4),
 ('book', 'Hana', 4),
 ('book', 'Ivy', 2),
 ('cancel', 'Ivy'),
 ('book', 'Jo', 1),
 ('cancel', 'Gus')]

# (level, function, arguments, answers we accept)
CASES = [
    (1, "open_seats", (CHART,), [[(1, 3), (1, 4), (1, 6), (1, 7), (1, 8), (2, 1), (2, 2), (2, 3), (2, 6), (2, 7), (2, 8), (2, 9), (3, 2), (3, 3), (3, 4), (3, 5), (3, 8), (3, 9), (4, 1), (4, 2), (4, 5), (4, 6), (4, 7), (4, 8), (4, 9), (5, 4), (5, 5), (5, 6)]]),
    (1, "open_seats", (SMALL,), [[(1, 1), (1, 2), (1, 3), (1, 4), (2, 2), (2, 3), (3, 1), (3, 2), (3, 3), (3, 4), (4, 1), (4, 4)]]),
    (1, "open_seats", (FULL,), [[(2, 2)]]),
    (2, "all_spots", (CHART, 2), [[[(1, 3), (1, 4)], [(1, 6), (1, 7)], [(1, 7), (1, 8)], [(2, 1), (2, 2)], [(2, 2), (2, 3)], [(2, 6), (2, 7)], [(2, 7), (2, 8)], [(2, 8), (2, 9)], [(3, 2), (3, 3)], [(3, 3), (3, 4)], [(3, 4), (3, 5)], [(3, 8), (3, 9)], [(4, 1), (4, 2)], [(4, 5), (4, 6)], [(4, 6), (4, 7)], [(4, 7), (4, 8)], [(4, 8), (4, 9)], [(5, 4), (5, 5)], [(5, 5), (5, 6)]]]),
    (2, "all_spots", (CHART, 3), [[[(1, 6), (1, 7), (1, 8)], [(2, 1), (2, 2), (2, 3)], [(2, 6), (2, 7), (2, 8)], [(2, 7), (2, 8), (2, 9)], [(3, 2), (3, 3), (3, 4)], [(3, 3), (3, 4), (3, 5)], [(4, 5), (4, 6), (4, 7)], [(4, 6), (4, 7), (4, 8)], [(4, 7), (4, 8), (4, 9)], [(5, 4), (5, 5), (5, 6)]]]),
    (2, "all_spots", (CHART, 4), [[[(2, 6), (2, 7), (2, 8), (2, 9)], [(3, 2), (3, 3), (3, 4), (3, 5)], [(4, 5), (4, 6), (4, 7), (4, 8)], [(4, 6), (4, 7), (4, 8), (4, 9)]]]),
    (2, "all_spots", (SMALL, 1), [[[(1, 1)], [(1, 2)], [(1, 3)], [(1, 4)], [(2, 2)], [(2, 3)], [(3, 1)], [(3, 2)], [(3, 3)], [(3, 4)], [(4, 1)], [(4, 4)]]]),
    (2, "all_spots", (FULL, 2), [[]]),
    (3, "best_spot", (CHART, 2), [(3, 3)]),
    (3, "best_spot", (CHART, 3), [(4, 6)]),
    (3, "best_spot", (CHART, 4), [(4, 6)]),
    (3, "best_spot", (CHART, 5), [None]),
    (3, "best_spot", (SMALL, 2), [(3, 2)]),
    (3, "best_spot", (SMALL, 4), [(3, 1)]),
    (3, "best_spot", (FULL, 1), [None]),
    (3, "best_spot", (BACK_TIE, 3), [(3, 1)]),
    (3, "best_spot", (LEFT_TIE, 1), [(1, 2)]),
    (4, "run_night", (CHART, EVENTS), [(['XXOOXOOOX', 'XXOXXOXXX', 'XOOOOXXOO', 'OOXXOXXXX', 'XXXOOOXXX'], {'Cam': (2, 7), 'Eli': (2, 1), 'Dee': (4, 6)}, ['Fay'])]),
    (4, "run_night", (SMALL, MORE_EVENTS), [(['XXXX', 'XOOX', 'OXOO', 'OXXO'], {'Hana': (1, 1), 'Jo': (3, 2)}, [])]),
    (5, "marathon_plan", (SHOWS, 2), [[(2, 5), (2, 2), (2, 2), (2, 2)]]),
    (5, "marathon_plan", (SHOWS, 3), [[(1, 4), (2, 1), (2, 1), (2, 1)], [(4, 7), (4, 7), (4, 7), (5, 4)]]),
    (5, "marathon_plan", (SHOWS, 5), [None]),
    (5, "marathon_plan", (SHOWS[1:3], 1), [[(2, 3), (2, 3)], [(4, 7), (4, 7)]]),
]


def plain(value):
    """Lists and tuples count as the same thing."""
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    if isinstance(value, dict):
        return {k: plain(v) for k, v in value.items()}
    return value


def run_case(name, args, accepted):
    function = getattr(student, name, None)
    if function is None:
        return f"{name} is missing"
    args = copy.deepcopy(args)
    before = copy.deepcopy(args)
    try:
        got = function(*args)
    except Exception:
        return f"{name} crashed:\n" + traceback.format_exc(limit=-1)
    if args != before:
        return f"{name} changed the data it was given. Make a copy instead."
    if plain(got) not in [plain(a) for a in accepted]:
        return f"{name} gave {got!r}\n      expected {accepted[0]!r}"
    return None


def main():
    reached = 0
    for level in range(1, 6):
        problem = None
        for case_level, name, args, accepted in CASES:
            if case_level == level:
                problem = run_case(name, args, accepted)
                if problem:
                    break
        if problem:
            print(f"Level {level}: not yet")
            print(f"      {problem}")
        else:
            print(f"Level {level}: works")
            if reached == level - 1:
                reached = level
    print()
    print(f"You've finished Level {reached} of 5." if reached else "Start with Level 1.")


if __name__ == "__main__":
    main()
