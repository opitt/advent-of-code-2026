PROG = "gbvbgrrrbvvrggrrrrborrbgooboooooborgbbborgbrvoobrovbobbrvobvvbvbvobrbbrrvrobrvrborbbvrrgvvvgrrbvbrbvoobrbbgrvrrbbrrrrobbvbbbbvgbrvrgbrobbvrbbrrrrbrvbrbbrogbbbvrbrvbgrrrgrobrgrrvvbvrbbrobobroobovrrggorbrbobbbrgbvbrrrbrrrvgbrvbggbrbrrorbrbbbbrbbvgrobooborvrbogbrvovbgvvbbbbvbbrrbbbgvbggobrgoobbovbbrrgrvvrroobbgbvbrovbgvvbbrrovbrvrgrrbbroboobbogbrgbobvrrbbrrrrbbrvbogvobbvbgvbborvorborrrrbvrrborbbbgbbvobobobvbvgrrbbgvroogbbovvrvoooogrgrbbgbrbgggbrorbrorrbbovbvbrrbgrbrgobboobgororboorbrvrobvgbrbbvorbgbrrgbgvvrobrrrgbvrrbvogbvoobbvbobvvobgvrbbbobovrbvbgrrbbborrrrgorrrvogrrobrgvrbbobbgbgbrrrrvvggoborrbbrrgbbbrvbbbobrrbgovbgbrgrbrobvorbovbgobrvgbbvorrvobbgvbrrogggrrbggbbbrbobbvorbborrvrgbgbbgobbogbbrrvbrrbrbbogrbvoobrrbbbrorbbbgobrgobogbrgboroogrgorrbbbggbroorrbggbrrorrvbgvrbbbrobbbrbbgrbbvrrgrbbvrborobgrobrovgggrbboorrvrvrrrvoogbobbogrrrorrrbvrboorvgbbrbrboroorrggorovvvobbgorrrbbbgbrbvbrooorbbgrbvooorvbvovo"
    
# Part 1 - version 1
def part1_v1(prog):
    dist = {
        "r": {"o": 1, "y": 2, "g": 3, "b": 4, "v": 5, "r": 6},
        "o": {"y": 1, "g": 2, "b": 3, "v": 4, "r": 5, "o": 6},
        "y": {"g": 1, "b": 2, "v": 3, "r": 4, "o": 5, "y": 6},
        "g": {"b": 1, "v": 2, "r": 3, "o": 4, "y": 5, "g": 6},
        "b": {"v": 1, "r": 2, "o": 3, "y": 4, "g": 5, "b": 6},
        "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6},
    }
    current, distance = "r", 0
    for next_wp in prog:
        distance, current = distance + dist[current][next_wp], next_wp
    return distance

print(part1_v1(PROG))
    
# Part 1 - version 2
def part1_v2(prog):
    BASE = "roygbvroygbv"
    calc_dist = lambda a, b: BASE.index(b, BASE.index(a) + 1) - BASE.index(a)
    current, distance = "r", 0
    for next_wp in prog: distance, current = distance + calc_dist(current, next_wp), next_wp
    return distance

print(part1_v2(PROG))

# Part 2 ---------
# identify the number of times each color appears in the program and sort them in order of 
# their distance from the starting point (r). Then, create a new program that consists of 
# the colors in order of their distance from the starting point, with each color appearing the number of times 
# it appears in the original program. Finally, calculate the distance the robot must travel for this new program.

current, distance = "", 0
newprog = ""
base = "rvbgyo"
while len(base):
    col = base[0]
    base = base[1:]
    col_count = PROG.count(col)
    if col_count > 0:
        newprog += col * col_count
        PROG = PROG.replace(col, "")

print(part1_v2(newprog))
