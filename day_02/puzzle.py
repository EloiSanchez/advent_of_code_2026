import sys
from collections import defaultdict


def read_input(file_path: str):
    with open(file_path, "r") as f:
        lines = [line.strip() for line in f]

    assert len(lines) == 1
    return lines[0]


def next_waypoint(current_pos: int, next_waypoint: str):
    waypoints = "roygbv"
    total_waypoints = len(waypoints)

    new_pos = waypoints.find(next_waypoint)

    travel_length = new_pos - current_pos
    if travel_length <= 0:
        travel_length += total_waypoints

    return travel_length, new_pos


def travel(program: str):
    pos, total_travel_length = 0, 0

    for waypoint in program:
        travel_length, pos = next_waypoint(pos, waypoint)
        total_travel_length += travel_length

    return total_travel_length


def rearrange(program: str):
    def find_max_distance(order_count: dict[str, int], current_pos):
        max_distance = ("0", 0, 0)
        for possible_order in order_count:
            distance, new_pos = next_waypoint(current_pos, possible_order)
            if distance > max_distance[1]:
                max_distance = (possible_order, distance, new_pos)
        return max_distance

    order_count: dict[str, int] = defaultdict(lambda: 0)
    for order in program:
        order_count[order] += 1

    pos = 0
    total_travelled = 0
    new_orders = ""
    while order_count:
        order, distance, pos = find_max_distance(order_count, pos)
        amount_orders = order_count.pop(order)
        total_travelled += (amount_orders - 1) * 6 + distance
        new_orders += order * amount_orders

    return new_orders, total_travelled


def main(file_path):
    program = read_input(file_path)

    print("p1:", travel(program))
    print("p1:", rearrange(program))


if __name__ == "__main__":
    main(sys.argv[1])
