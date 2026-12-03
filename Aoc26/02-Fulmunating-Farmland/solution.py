order = "roygbv"

with open("test_part01.txt") as file:
    program = file.read().strip()

"""
    Part 01
"""
pos = 0
total = 0
for ch in program:
    target = order.index(ch)
    step = (target - pos) % 6 or 6
    total += step
    pos = target

print(total)

"""
    Part 2
"""
counts = [program.count(c) for c in order]

pos = 0
total = 0
for _ in range(len(program)):
    for d in range(6, 0, -1):  # try the furthest move first
        t = (pos + d) % 6
        if counts[t] > 0:
            counts[t] -= 1
            total += d
            pos = t
            break

print(total)
