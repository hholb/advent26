with open("day2_input.txt", "r") as f:
    path = list(f.readline().strip())

nodes = list("roygbv")


class Walker:
    def __init__(self, nodes):
        self.distance = 0
        self.nodes = nodes
        self.pos = 0

    def to(self, node):
        if self.nodes[self.pos] == node:
            self.distance += 6
            return

        while self.nodes[self.pos] != node:
            self.pos = (self.pos + 1) % len(self.nodes)
            self.distance += 1


def travel(path, nodes):
    w = Walker(nodes)
    for p in path:
        w.to(p)

    return w.distance


def test_travel():
    test1 = list("roygbv")
    assert travel(test1, nodes) == 11

    test2 = list("vbgyor")
    assert travel(test2, nodes) == 30

    test3 = list("vvvvvv")
    assert travel(test3, nodes) == 35


def longest(path, nodes):
    from collections import deque

    d = deque(nodes)
    start = path[0]
    d.reverse()
    d.rotate(d.count(start))

    new = []
    for n in d:
        while n in path:
            new.append(n)
            path.remove(n)
    return new


def test_longest():
    case0 = list("rybryb")
    test0 = longest(case0, nodes)
    assert test0 == list("rrbbyy"), f"Expected 'rrbbyy' got {test0}"
    d = travel(test0, nodes)
    assert d == 32, f"Expected 32 got {d}"

    case1 = list("vrvbvg")
    test1 = longest(case1, nodes)
    assert test1 == list("rvvvbg"), f"Expected: 'rvvbg' got {test1}"

    case2 = list("groovyyoyo")
    l = longest(case2, nodes)
    d = travel(l, nodes)
    assert d == 55, f"Expected 55 got {d}\nPath: {l}"

    case3 = list("roygbvroygbvroygbv")
    l = longest(case3, nodes)
    d = travel(l, nodes)
    assert d == 103, f"Expected 103 got {d}\nPath: {l}"


test_longest()


print(f"Part 1: {travel(path, nodes)}")
print(f"Part 2: {travel(longest(path, nodes), nodes)}")
