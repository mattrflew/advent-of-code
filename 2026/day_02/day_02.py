# https://adventofcode.com/2026/day/2

# Read input
with open("input.txt", "r") as f:
    program = [line.strip() for line in f][0]

# --------------------
# Part 1
# --------------------

# Define the ROYGBV repeating pattern, using the value in dictionary to indicate index/distance between values in pattern.
pattern = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

def calc_step_size(pattern, current, next_letter):
    '''
    Given the current position, calculate the step size to another letter in pattern.
    Accounts for the repeating nature of pattern(i.e. roygbvroygbv...) and only considers forward moves.
    '''
    diff = pattern[current] - pattern[next_letter]
    
    if diff == 0:
        return 6
    elif diff < 0:
        return abs(diff)
    else:
        return 6 - diff

# Initialize
distance = 0

# Always start on Red
current = 'r'

# Loop through the program, summing the distance
for letter in program:
    distance += calc_step_size(pattern, current, letter)
    current = letter

print(f"Part 1: {distance}")

# --------------------
# Part 2
# --------------------

def value_counts(program):
    counts = {}
    for x in program:
        if x not in counts.keys():
            counts[x] = 1
        else:
            counts[x] += 1
    return counts

def find_biggest_step(counts, current):
    '''
    Given a value-counts dictionary and a current letter, find the largest step size.  
    '''
    possible_steps = counts.keys()
    
    diff = 0
    letter = None
    for step in possible_steps:
        this_diff = calc_step_size(pattern, current, step)
        if this_diff > diff:
            diff = this_diff
            letter = step
    
    return diff, letter


# Initialize
counts = value_counts(program)
distance = 0

# Always start on Red
current = 'r'

while counts:
    # Find the largest step to the next available letter
    diff, letter = find_biggest_step(counts, current)
    
    # Add the distance of the move to next available letter
    distance += diff
    
    # Add the total number of this letter to the distance (i.e number of self moves, r -> r, v -> v, etc.)
    distance += 6*(counts[letter]-1)
    
    # Remove this letter from the value counts
    counts.pop(letter, None)
    
    # Reinitialize the current letter
    current = letter

print(f"Part 2: {distance}")