# --- Day 2: Fulminating Farmland ---

def part1():
    # program = "obbvb" # 16
    program = open("../inputs/day-02.txt").read().strip()
    # program = "yybboovybrybvvroyorobrbvyyvyobvbyooyryoybbbyyborybobrbyoyovbbrvybovybvroyyobbvrobbrovryvvbovybrvobbyyybovbyyyoyrobrroryrboboyrvyrbroyyvooroyooobyboovrbbbbbovobbyroobrovyrvyrybobyybyybvovooovyvrorbvbvbyoyvbovrooyvvyovyyvrbvvyboyrbrvbrovbovrbvvoooryyvvoooybyyvrryroybbbbovvrrbvboobvobvvvvooobvbyrovovboooyorrbvrvoooybyyvoovobbyvooybybbovrobbvrbboyybvbobvvyvvbrbybobybbrvvbbvbvyoobovvyboboyobboovoooboyoobbvobbbybbooyyovyyvovbvoyvrooyorobrbobboyobrybrooovyyrrboovbbbvryyorboyyyboyybbvbbvvrbrobyoooyovooyybooooybvobbbobvoyyrrobybvbybboybybybyyobovyorbobbvvvvbvrvvoyovovobvvoobyryrrvyybyvoyooyyoboyyvyoobvrrrvrybbrbbvbbyyvoyooyvobvbrvbobryrvobvvvooyvoryybbbbyroryoooybbvbrvrbvooroyoboobyvobvvvyybyvoroobyoyboooybrorbrbrrvbvoybrvovooyyoobbvbvvbvoovvbyborvovborbbbbbrbvbybovyyryvobrbyvyvbvryvrboybororobybybbbooybvbbvboyrbbbryboyvvybvbvyvvovybyyoyrrbrbvryovvbybovvobbvoyoobyoyvoyoybbybvbybyyobyorvvobybovvyvbroyororbybvvbyrbboyrovoyobbbb" 
    # A robot with program roygbv would travel a total distance of 11.
    # A robot with program vbgyor would travel a total distance of 30.
    # A robot with program vvvvvv would travel a total distance of 35.
    #Starting at a red waypoint, what distance would the program cause the robot to travel?
    # For example, using ^ to mark the robot's current position, suppose the robot had a program of obbvb:

    waypoints = "roygbv"
    position = 0
    distance = 0
    for color in program:
        next_position = waypoints.index(color)
        distance += (next_position - position) % len(waypoints) or len(waypoints)
        position = next_position
    return distance

def part2():
    # program = "rybryb"
    program = open("../inputs/day-02.txt").read().strip()

    waypoints = "roygbv"
    position = 0
    distance = 0

    # So, your job is to rearrange the colors in the robot's program so that each color causes the robot to move as far as possible. For example, suppose the robot had an initial program of rybryb:
    # So, the program rybryb could be rearranged into rrbbyy, giving a total distance of 32.

    # Rearrange the program to maximize the distance
    program = sorted(program, key=lambda c: -((waypoints.index(c) - position) % len(waypoints) or len(waypoints)))
    for color in program:
        next_position = waypoints.index(color)
        distance += (next_position - position) % len(waypoints) or len(waypoints)
        position = next_position    

    # print(f"program: {program}")
    # print(f"distance: {distance}")
    return distance
    
if __name__ == "__main__":
    print("Part 1:", part1())
    print("Part 2:", part2())

