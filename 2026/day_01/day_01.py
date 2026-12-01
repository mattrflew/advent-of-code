# https://adventofcode.com/2026/day/1

# Read input
with open("input.txt", "r") as f:
    IDs = [line.strip() for line in f]
IDs = [int(id) for id in IDs]

# --------------------
# Part 1
# --------------------

# Create a value/counts dictionary of the IDs in the list
counts = {}
for id in IDs:
    if id not in counts.keys():
        counts[id] = 1
    else:
        counts[id] += 1

# Find the 3 most commonly occuring IDs
n = 3
top_n = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:n]

# Multiply the IDs to get the answer
result = top_n[0][0]*top_n[1][0]*top_n[2][0]

print(f"Part 1: {result}")

# --------------------
# Part 2
# --------------------

# Find the 3 least commonly occuring IDs
n = 3
bottom_n = sorted(counts.items(), key=lambda x: x[1], reverse=False)[:n]

# Multiply the IDs to get the answer
result = bottom_n[0][0]*bottom_n[1][0]*bottom_n[2][0]

print(f"Part 2: {result}")