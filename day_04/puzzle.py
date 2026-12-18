import sys


def read_input(file_path: str):
    with open(file_path, "r") as f:
        return [[x for x in line.strip()] for line in f]


def minimum_instructions(instruction: list[str]) -> int:

    # Try from smallest possible length to largest
    for test_length in range(1, len(instruction) + 1):

        # Create candidate starting with all wildcards
        candidate = ["?"] * test_length

        # Track whether current length is working
        works = True

        # For each color in the remaining, try to fit it in current length
        for idx, char in enumerate(instruction):

            if char == "?":
                continue

            # For colors in remaining at greater lenght than
            idx = idx % test_length

            # If new char can be fit into current candidate, continue
            if candidate[idx] in (char, "?"):
                candidate[idx] = char

            # Else, current candidate (and test length) does not work
            else:
                works = False
                break

        # If test length worked, return it, else continue
        if works:
            return test_length

    raise RuntimeError(f"{instruction=} could not be handled")


def main(file_path):
    instructions = read_input(file_path)

    p1 = 0
    mega_instruction = []
    for instruction in instructions:
        p1 += minimum_instructions(instruction)
        mega_instruction += instruction

    print("p1:", p1)

    p2 = minimum_instructions(mega_instruction)
    print("p2:", p2)


if __name__ == "__main__":
    main(sys.argv[1])
