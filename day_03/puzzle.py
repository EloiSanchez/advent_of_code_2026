import sys


def read_input(file_path: str):
    trees = []
    i, j = 0, 0
    with open(file_path, "r") as f:
        for i, line in enumerate(f.readlines()):
            for j, char in enumerate(line):
                if char == "#":
                    trees.append((i, j))

    return trees, i, j


def is_square(
    tree: tuple[int, int], candidate: tuple[int, int], trees: list[tuple[int, int]]
):
    distance = candidate[0] - tree[0]
    return ((tree[0], tree[1] + distance) in trees) and (
        (candidate[0], candidate[1] + distance) in trees
    )


def find_squares(trees: list[tuple[int, int]], rows: int):
    count = 0
    for tree in trees:
        x, y = tree

        while x < rows:
            x += 1
            if ((x, y) in trees) and is_square(tree, (x, y), trees):
                count += 1

    return count


def is_rotated_square(
    tree: tuple[int, int], candidate: tuple[int, int], trees: list[tuple[int, int]]
):
    dx, dy = candidate[0] - tree[0], candidate[1] - tree[1]
    ux, uy = -dy, dx
    return ((tree[0] + ux, tree[1] + uy) in trees) and (
        (candidate[0] + ux, candidate[1] + uy) in trees
    )


def find_all_squares(trees: list[tuple[int, int]], rows: int, cols: int):
    count = 0

    for idx, tree in enumerate(trees):

        candidates = trees[idx + 1 :]
        for candidate in candidates:
            count += is_rotated_square(tree, candidate, candidates)

    return count


def main(file_path):
    trees, rows, cols = read_input(file_path)

    p1 = find_squares(trees, rows)
    print("p1:", p1)

    p2 = find_all_squares(trees, rows, cols)
    print("p2:", p2)


if __name__ == "__main__":
    main(sys.argv[1])
