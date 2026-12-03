# https://adventofcode.com/2026/day/3

import numpy as np

# Read input
with open("input.txt", "r") as f:
    grid = [line.strip() for line in f]

# Convert grid to binary (1->Tree, else 0)
# Represent as np array
grid = [[c for c in line] for line in grid]
grid = [[1 if c=='#' else 0 for c in line] for line in grid]
grid = np.array(grid)

# --------------------
# Part 1
# --------------------

# Initialize
count = 0
rows, cols = grid.shape

# Loop through grid
for j in range(rows):
    for k in range(cols):
        # If tree
        if grid[j,k]:
            # Loop through columns row, trying to find another tree
            for kk in range(k+1, cols):
                # If another tree in row found
                if grid[j,kk]:
                    # Calculate distance in row
                    dist = kk - k
                    
                    # See if trees exist in other corners of a possible square, if yes count the tree
                    # Calculate the indices first and see if out of range
                    jj = j + dist
                    if jj > rows - 1:
                        continue
                    else:
                        # Trees exist in other possible square corners
                        if grid[jj, k] and grid[jj,kk]:
                            count += 1

print(f"Part 1: {count}")

# --------------------
# Part 2
# --------------------

def is_valid_idx(idx, rows, cols):
    '''
    Return True if idx is in bounds of rows and cols.
    '''
    return (0 <= idx[0] < rows) and (0 <= idx[1] < cols)

# Initialize
count = 0
rows, cols = grid.shape

# Loop through grid
for j in range(rows):
    for k in range(cols):
        # If tree
        if grid[j,k]:
            # Loop through columns to right of, and rows below
            for kk in range(k+1, cols):
                for jj in range(j, rows):
                    # If another tree is found
                    if grid[jj,kk]:
                        # Calculate horizontal and vertical distance from starting tree
                        h_dist = kk - k
                        v_dist = jj - j
                        
                        # Determine indices of other potential corners
                        c3 = (jj + h_dist, kk - v_dist)
                        c4 = (j + h_dist, k - v_dist)
                        
                        # If other potential corners are valid indices and contain trees, add to count
                        if is_valid_idx(c3, rows, cols) and is_valid_idx(c4, rows, cols) and grid[c3] and grid[c4]:
                            count += 1

print(f"Part 2: {count}")