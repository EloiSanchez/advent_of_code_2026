import sys
from collections import defaultdict


def read_input(file_path: str):
    with open(file_path, "r") as f:
        lines = [int(x) for x in [line.strip() for line in f]]

    return lines


def top_elements(elements: list[int]):

    counter = defaultdict(lambda: 0)
    for element in elements:
        counter[element] += 1

    top = [(0, 0), (0, 0), (0, 0)]
    least = [(0, 10000), (0, 10000), (0, 10000)]
    for element, count in counter.items():
        for i, (_, top_count) in enumerate(top):
            if count > top_count:
                top.insert(i, (element, count))
                top.pop()
                break

        for i, (_, least_count) in enumerate(least):
            if count < least_count:
                least.insert(i, (element, count))
                least.pop()
                break
    return top, least


def main(file_path):
    input = read_input(file_path)
    top, least = top_elements(input)

    print(top, top[0][0] * top[1][0] * top[2][0])
    print(least, least[0][0] * least[1][0] * least[2][0])


if __name__ == "__main__":
    main(sys.argv[1])
