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


def count_squares(map):
    trees = find_trees(map)

    count = 0
    for tree in trees:
        count += num_squares(tree, map)

    return count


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


with open("day3_input.txt", "r") as f:
    input = f.readlines()
    raw = ""
    for l in input:
        raw += l

part_1 = count_squares(build_map(raw))
print(f"Part 1: {part_1}")

map = build_map(raw)


def is_square(top, right, map):
    dx, dy = (right[1] - top[1], right[0] - top[0])
    bottom = (right[0] + dx, right[1] - dy)
    left = (bottom[0] - dy, bottom[1] - dx)

    out_of_bounds = False
    for point in [right, bottom, left]:
        x, y = point
        if (x >= len(map) or y >= len(map[0])) or (x < 0 or y < 0):
            out_of_bounds = True

    if out_of_bounds:
        return False

    return all(
        [
            map[right[0]][right[1]] == "#",
            map[bottom[0]][bottom[1]] == "#",
            map[left[0]][left[1]] == "#",
        ]
    )


def count_rotated(map):
    count = 0

    trees = find_trees(map)

    for tree in trees:
        top = tree
        r, c = top[0], top[1] + 1
        while r < len(map):
            while c < len(map[r]):
                if map[r][c] == "#" and is_square(top, (r, c), map):
                    count += 1
                c += 1
            r += 1
            c = top[1] + 1

    return count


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
    # if case == casej:
    #     breakpoint()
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

part_2 = count_rotated(map)

print(f"Part 2: {part_2}")
