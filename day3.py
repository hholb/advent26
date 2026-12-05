def build_map(raw_map):
    return [list(row.strip()) for row in raw_map.split()]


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


def find_corners(top, right):
    # find where bottom and left corners should be
    dx, dy = (right[1] - top[1], right[0] - top[0])
    bottom = (right[0] + dx, right[1] - dy)
    left = (bottom[0] - dy, bottom[1] - dx)

    return top, right, bottom, left


def is_square(top, right, map):
    _, _, bottom, left = find_corners(top, right)

    # check that the corners are in bounds
    for point in [bottom, left]:
        x, y = point
        if (x >= len(map) or y >= len(map[0])) or (x < 0 or y < 0):
            return False

    return all(
        [
            map[bottom[0]][bottom[1]] == "#",
            map[left[0]][left[1]] == "#",
        ]
    )


def count_rotated(map):
    count = 0

    trees = find_trees(map)

    for tree in trees:
        # assume every tree is the top-left corner of a rotated square
        top = tree
        for tree in trees:
            if tree == top:
                continue

            # all 'right' corners are down and to the right of the top corner
            possible_corner = tree[0] >= top[0] and tree[1] > top[1]
            if possible_corner and is_square(top, tree, map):
                count += 1

    return count


if __name__ == "__main__":
    with open("day3_input.txt", "r") as f:
        input = f.readlines()
        raw = ""
        for l in input:
            raw += l

    map = build_map(raw)

    part_1 = count_squares(map)
    print(f"Part 1: {part_1}")

    part_2 = count_rotated(map)
    print(f"Part 2: {part_2}")
