from day3 import build_map, count_rotated, count_squares

case0 = """
#...#
.....
.....
.....
#...#
"""

case1 = """
.#..#
.....
.....
.#..#
.....
"""

case2 = """
.....
.....
.##..
.##..
.....
"""

case3 = """
#.###
.##.#
##.##
.#.#.
.##.#
"""


for test_case in [case0, case1, case2, case3]:
    test = count_squares(build_map(test_case))
    assert test == 1, f"Expected 1 got {test}"

case4 = """
#..#
.##.
.##.
#..#
"""

case5 = """
#...#
.....
..#.#
.....
#.#.#
"""

case6 = """
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
"""

case7 = """
.##..
.##.#
.....
#.##.
..##.
"""

for test_case in [case4, case5, case6, case7]:
    test = count_squares(build_map(test_case))
    assert test == 2, f"Expected 2 got {test}"


case8 = """
#.#.#
.....
#.#.#
.....
#.#.#
"""

test = count_squares(build_map(case8))
assert test == 5, f"Expected 5 got {test}"


case9 = """
#####
#####
#####
#####
#####
"""

test = count_squares(build_map(case9))
assert test == 30, f"Expected 30 got {test}"


casei = """
#...#
.....
.....
.....
#...#
"""

casej = """
.#...
....#
.....
#....
...#.
"""

casek = """
..#..
.....
#...#
.....
..#..
"""

casel = """
....#..
.......
#......
.......
......#
.......
..#....
"""

for case in [casei, casej, casek, casel]:
    test = count_rotated(build_map(case))
    assert test == 1, f"Expected 1 got {test} for case {case}"


case10 = """
#.###
.##.#
##.##
.#.#.
.##.#
"""

test = count_rotated(build_map(case10))
assert test == 5, f"Expected 5 got {test}"

case11 = """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""

test = count_rotated(build_map(case11))
assert test == 6, f"Expected 6 got {test}"
