# https://adventofcode.com/2026/day/4
from itertools import product

# --------------------
# Part 1
# --------------------
# This section displays a naive approach to the problem, which gets redone/optimized in Part 2.
# The naive approach is not appropriate for Part 2, but works for Part 1.

# The Part 1 approach builds possible pattern combinations and performs checks.

# Read input
with open("input.txt", "r") as f:
    barcodes = [line.strip() for line in f]

def find_pattern(s):
    n = len(s)
    # Loop through characters in string, building pattern
    for i in range(n):
        # Make pattern from string
        pat = s[:(i+1)]
        n_pat = len(pat)
        
        # Ceiling division, determine number of times to repeat pattern
        n_rep = -(-n // n_pat)
        
        # Create new string with the repeating pattern, and clip to same length as original string
        s_pat = pat*n_rep
        s_pat = s_pat[:n] 
        
        # Return if repeated pattern's string is the same as original
        if s_pat == s:
            return pat

def build_possible_strings(s, possible_chars):
    '''
    Given a string s containing a '?' wildcard, fill wildcards with values in possible_chars to get all possible combinations.
    '''
    choices = ''.join(possible_chars)
    pools = [choices if char == '?' else [char] for char in s]
    return [''.join(combo) for combo in product(*pools)]

def find_len_shortest_pattern(s):
    
    # Determine the unique characters in string
    unique_chars = set(s)
    
    # If string only contains one character OR two characters where one is the ? wildcard, the length of the shortest repeating pattern is 1
    if ('?' in unique_chars and len(unique_chars) == 2) or (len(unique_chars) == 1):
        return 1
    
    # Determine the non-wildcard characters in string
    possible_chars = unique_chars - {'?'}
    
    # Fill wildcards with non-wildcard characters and build all potential strings
    possible_s = build_possible_strings(s, possible_chars)
    
    # For each possible string, determine the length of the smallest repeating pattern
    # Initialize output with the maximum length of a pattern (the length of input string)
    output = len(s)
    
    for ps in possible_s:
        pat = find_pattern(ps)
        
        # early exit condition, if length of pattern is the same length as the number of unique characters (not including wildcard) in string, return
        # This is the minimum length of a repeating pattern and don't need to continue searching
        if len(pat) == len(possible_chars):
            return len(pat)

        # Otherwise, see if this pattern beats the current best and keep trying combinations
        elif len(pat) < output:
            output = len(pat)
    
    return output

# Initialize
output = 0

for s in barcodes:
    output += find_len_shortest_pattern(s)

print(f"Part 1: {output}")

# --------------------
# Part 2
# --------------------
# The solution here could also be used for Part 1.

def is_valid_substring(substring):
    '''
    Return True if substring contains only one unique character OR if substring contains two unique characters with one being the wildcard ?.
    '''
    unique_chars = set(substring)
    return ('?' in unique_chars and len(unique_chars) == 2) or (len(unique_chars) == 1)

def find_len_shortest_pattern(s):
    n = len(s)
    chars = set(s)
    unique_c = chars - {'?'}
    n_unique = len(unique_c)
    
    # Early exit, if input was all wildcards
    if n_unique == 0:
        return 1
    
    for L in range(n_unique, n+1):
        wrapped = [s[i::L] for i in range(L)]
        
        logi = [is_valid_substring(substring) for substring in wrapped]
        
        if all(logi):
            return L

# Read in the input
with open("input.txt", "r") as f:
    barcodes = [line.strip() for line in f]
# Join the barcodes together into one string to get puzzle input
s = ''.join(barcodes)

output = find_len_shortest_pattern(s)

print(f"Part 2: {output}")