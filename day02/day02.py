# Given a string of colours, calculate the distance the robot travels. It's the same pattern of colours

# Map colours to numbers

with open("input.txt") as f:
    data = f.read().strip()


examples = {"obbvb": 16, "roygbv": 11, "vbgyor": 30, "vvvvvv": 35}


def robot_steps(program):
    colours = "roygbv"
    current = 0
    total = 0
    for x in program:
        target = colours.index(x)
        if target <= current:
            distance = (target-current) + 6
        else:
            distance = (target-current)
        current = target
        total += distance
    return(total)

for program, expected in examples.items():
    assert robot_steps(program) == expected, f"{program}: got {robot_steps(program)}, expected {expected}"

print(robot_steps(data))

