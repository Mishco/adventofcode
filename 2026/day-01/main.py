# --- Day 1: Dusty Shed ---
from collections import Counter
    
test = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

def part1():

    data = open("../inputs/day-01.txt").readlines()
    test = [int(x) for x in data]

    # three most common items in the dusty shed
    # test = test.strip().split("\n")
    # test = [int(x) for x in test]

    counter = Counter(test)
    most_common = counter.most_common(3)
    print(most_common)

    # multiply the counts of the three most common items
    multiply_counts = 1
    for res, _ in most_common:
        multiply_counts *= res
    print(multiply_counts)  

def part2():

    data = open("../inputs/day-01.txt").readlines()
    test = [int(x) for x in data]

    counter = Counter(test)
    ## three least common IDs
    least_common = counter.most_common()[:-4:-1]
    print(least_common)

    # multiply the counts of the three least common items
    multiply_least_counts = 1
    for res, _ in least_common:
        multiply_least_counts *= res
    print(multiply_least_counts)


if __name__ == "__main__":
    part1()
    part2()
