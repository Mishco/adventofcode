# --- Day 3: Foggy Forest ---
from itertools import combinations


def part1():
    # lines = """
    # #.###
    # .##.#
    # ##.##
    # .#.#.
    # .##.#
    # """ 

    # This map contains 5 squares (four small and one large):

    # #.#.#
    # .....
    # #.#.#
    # .....
    # #.#.#

    # This map contains 30 squares:

    # #####
    # #####
    # #####
    # #####
    # #####

    # lines = [line.strip() for line in lines.strip().split("\n")]
    with open("../inputs/day-03.txt") as f:
        lines = [line.strip() for line in f.read().strip().split("\n")]

    width = len(lines[0])
    height = len(lines)
    trees = 0

    for r in range(height):
        for c in range(width):
            if lines[r][c] == "#":
                continue 

            for d in range(1, min(height - r, width - c)):
                if (lines[r + d][c] == "#" and
                    lines[r][c + d] == "#" and
                    lines[r + d][c + d] == "#"):
                    trees += 1
    
    
    return trees



def part2():
    lines = """
#######
#######
#######
#######
#######
#######
#######
"""
    # lines = [line.strip() for line in lines.strip().split("\n")]
    with open("../inputs/day-03.txt") as f:
        lines = [line.strip() for line in f.read().strip().split("\n")]
    
    trees = {(x, y) for y, row in enumerate(lines) for x, cell in enumerate(row) if cell == "#"}
    squares = 0
    
    for (x1, y1), (x2, y2) in combinations(trees, 2):
        x_sum, y_sum = x1 + x2, y1 + y2
        dx, dy = x2 - x1, y2 - y1
        
        if (x_sum - dy) % 2 or (y_sum + dx) % 2:
            continue
        
        corner1 = ((x_sum - dy) // 2, (y_sum + dx) // 2)
        corner2 = ((x_sum + dy) // 2, (y_sum - dx) // 2)
        
        if corner1 in trees and corner2 in trees:
            squares += 1
    
    return squares // 2
 


if __name__ == "__main__":
    print("Part 1:", part1())
    print("Part 2:", part2())
