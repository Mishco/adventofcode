# --- Day 4: Perilous Pier ---

def min_instructions(barcode):
    for p in range(1, len(barcode) + 1):
        # the color required at each slot mod p
        pattern = [None] * p  
        ok = True
        
        for i, c in enumerate(barcode):

            # illegible: any color works here
            if c == '?':
                continue  
            
            slot = i % p
            
            if pattern[slot] is None:
                pattern[slot] = c
            elif pattern[slot] != c:
                ok = False
                break
        if ok:
            return p
    # unreachable, since p = len(barcode) always works
    return len(barcode)


def part1():
    # six colors: red (r), orange (o), yellow (y), green (g), blue (b), and violet (v).
    # ? Any colour
    # shortest sequence of instructions possible
    with open('../inputs/day-04.txt') as f:
        barcodes = [line.strip() for line in f if line.strip()]
    return sum(min_instructions(b) for b in barcodes)


def part2():
    # What is the fewest number of instructions required to reprint the single giant barcode?
    # with open('example.txt') as f:
    with open('../inputs/day-04.txt') as f:
        barcode = ''.join(line.strip() for line in f)  # join everything into one barcode
    return min_instructions(barcode)

if __name__ == "__main__":
    print("Part 1:", part1())
    print("Part 2:", part2())
