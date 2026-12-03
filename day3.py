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


def build_map(input):
    return [list(row.strip()) for row in input.split()]


def find_trees(map):
    trees = []
    for r, row in enumerate(map):
        for c, col in enumerate(row):
            if col == "#":
                trees.append((r, c))
    return trees


def num_squares(tree, map):
    top_left = tree
    row = top_left[0]
    col = top_left[1] + 1

    count = 0
    while col < len(map[0]):
        # find the top right corner if any
        if map[row][col] == "#":
            edge = col - top_left[1]
            if col >= len(map[0]) or row + edge >= len(map):
                col += 1
                continue
            # check if there are matching bottom corners
            if map[row + edge][top_left[1]] == "#" and map[row + edge][col] == "#":
                count += 1
        col += 1

    return count


def count_sqaures(map):
    trees = find_trees(map)

    count = 0
    for tree in trees:
        count += num_squares(tree, map)

    return count


for test_case in [case0, case1, case2, case3]:
    test = count_sqaures(build_map(test_case))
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
    test = count_sqaures(build_map(test_case))
    assert test == 2, f"Expected 2 got {test}"


case8 = """
#.#.#
.....
#.#.#
.....
#.#.#
"""

test = count_sqaures(build_map(case8))
assert test == 5, f"Expected 5 got {test}"


case9 = """
#####
#####
#####
#####
#####
"""

test = count_sqaures(build_map(case9))
assert test == 30, f"Expected 30 got {test}"


with open("day3_input.txt", "r") as f:
    input = f.readlines()
    raw = ""
    for l in input:
        raw += l

part_1 = count_sqaures(build_map(raw))
print(f"Part1: {part_1}")
