# --- Day 7: Lava Flows ---

import re
from fractions import Fraction


def parse_instructions(lines):
    instructions = []
    patterns = (
        ("at", re.compile(r"^([A-Z]+) is at ([+-]?\d+),([+-]?\d+)$")),
        ("offset", re.compile(r"^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$")),
        ("between", re.compile(r"^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$")),
    )

    for line_number, raw_line in enumerate(lines, start=1):
        line = raw_line.strip()
        if not line:
            continue

        for kind, pattern in patterns:
            match = pattern.fullmatch(line)
            if match:
                name, *arguments = match.groups()
                instructions.append((name, kind, *arguments))
                break
        else:
            raise ValueError(f"Invalid instruction on line {line_number}: {line!r}")

    return instructions


def find_location(target="SHOVEL"):
    with open('../inputs/day-07.txt') as f:
        lines = f.read().splitlines()

    instructions = parse_instructions(lines)
    locations = {}
    equations = []

    # Each instruction becomes an equation with the same coefficients for x and y.
    for name, kind, *arguments in instructions:
        coefficients = {name: 1}
        if kind == "at":
            x, y = arguments
            result = (Fraction(x), Fraction(y))
        elif kind == "offset":
            dx, dy, base = arguments
            coefficients[base] = coefficients.get(base, 0) - 1
            result = (Fraction(dx), Fraction(dy))
        else:
            first, second = arguments
            coefficients[name] = 2
            for other in (first, second):
                coefficients[other] = coefficients.get(other, 0) - 1
            result = (Fraction(0), Fraction(0))
        equations.append((coefficients, result))

    # First resolve equations with only one unknown location.
    while True:
        updated = False
        for coefficients, result in equations:
            unknown = []
            for name, coefficient in coefficients.items():
                if coefficient and name not in locations:
                    unknown.append(name)
            if len(unknown) != 1:
                continue

            name = unknown[0]
            x, y = result
            for known, coefficient in coefficients.items():
                if known in locations:
                    known_x, known_y = locations[known]
                    x -= coefficient * known_x
                    y -= coefficient * known_y
            coefficient = coefficients[name]
            locations[name] = (x / coefficient, y / coefficient)
            updated = True

        if target in locations:
            return locations[target]
        if not updated:
            break

    # Eliminate shared unknowns when several equations must be solved together.
    pivots = {}
    for coefficients, result in equations:
        row = {}
        x, y = result
        for name, coefficient in coefficients.items():
            if not coefficient:
                continue
            if name in locations:
                known_x, known_y = locations[name]
                x -= coefficient * known_x
                y -= coefficient * known_y
            else:
                row[name] = Fraction(coefficient)

        for pivot, (pivot_row, pivot_x, pivot_y) in pivots.items():
            factor = row.get(pivot, 0)
            if not factor:
                continue
            for name, coefficient in pivot_row.items():
                value = row.get(name, 0) - factor * coefficient
                if value:
                    row[name] = value
                else:
                    row.pop(name, None)
            x -= factor * pivot_x
            y -= factor * pivot_y

        if not row:
            if x or y:
                raise ValueError("Inconsistent location instructions")
            continue

        pivot = next((name for name in row if name != target), target)
        factor = row[pivot]
        pivot_row = {name: coefficient / factor for name, coefficient in row.items()}
        x, y = x / factor, y / factor
        if pivot == target:
            return x, y
        pivots[pivot] = (pivot_row, x, y)

    raise ValueError(f"Could not resolve location {target!r}")


def format_coordinate(value):
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def part1():
    x, y = find_location()
    return f"{format_coordinate(x)},{format_coordinate(y)}"


def part2():
    x, y = find_location(target="X")
    return f"{format_coordinate(x)},{format_coordinate(y)}"


if __name__ == "__main__":
    print("Part 1:", part1())
    print("Part 2:", part2())

