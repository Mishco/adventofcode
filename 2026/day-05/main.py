# --- Day 5: Rhythmic Factory ---

def press(display, button):
    if button.isdigit():
        return button if display == "0" else display + button

    value = int(display)
    if button.startswith("*") and button[1:].isdigit():
        return str(value * int(button[1:]))
    if button.startswith("/") and button[1:].isdigit():
        divisor = int(button[1:])
        if divisor == 0:
            raise ValueError("Cannot divide by zero")
        return str(value // divisor)
    if "->" in button:
        old, new = button.split("->")
        if old.isdigit() and new.isdigit():
            return display.replace(old, new)
    if button == "oct":
        return format(value, "o")
    if button == "bksp":
        return display[:-1] or "0"
    raise ValueError(f"Unknown button: {button}")


def reachable_numbers(buttons, max_presses=None, max_digits=4):
    seen = {"0"}
    frontier = {"0"}
    presses = 0

    while frontier and (max_presses is None or presses < max_presses):
        next_displays = set()
        for display in frontier:
            for button in buttons:
                next_displays.add(press(display, button))

        frontier = set()
        for display in next_displays:
            if display not in seen and (max_digits is None or len(display) <= max_digits):
                frontier.add(display)

        seen.update(frontier)
        presses += 1

    return {int(display) for display in seen}


def read_buttons():
    with open('../inputs/day-05.txt') as f:
        lines = f.read().split()
    return [button[1:-1] for button in lines]


def part1():
    return sum(reachable_numbers(read_buttons(), max_presses=3, max_digits=None))


def part2():
    return sum(reachable_numbers(read_buttons()))


if __name__ == "__main__":
    print("Part 1:", part1())
    print("Part 2:", part2())
