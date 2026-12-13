from collections import Counter
from tracemalloc import start

starting_waypoint = 'r'
with open('input.txt') as f:
    instructions = starting_waypoint + f.read().strip()

paired_instructions = [instructions[i-1] + instructions[i] for i in range(1, len(instructions))]

pattern = 'roygbv'
two_patterns = pattern + pattern

# each pair has an associated path length
path_length = {}
i1, i2 = 0, 1
while i1 < len(pattern):
    path_length[two_patterns[i1]+two_patterns[i2]] = i2-i1
    if two_patterns[i1] == two_patterns[i2]:
        i1 += 1
        i2 = i1+1
    else:
        i2 += 1

solution1 = 0
for pair in paired_instructions:
    solution1 += path_length[pair]
print('p1 solution: ', solution1)

# rearrange the instructions for maximum path length
with open('input.txt') as f:
    instructions_counter = Counter(f.read().strip())
    # instructions_counter = Counter('rybryb')
    # instructions_counter = Counter('vrvbvg')
    # instructions_counter = Counter('groovyyoyo')
    # instructions_counter = Counter('roygbvroygbvroygbv')
new_sequence = [''] * (instructions_counter.total()+1)
new_sequence[0] = starting_waypoint

total_max_length = 0
for i in range(1, len(new_sequence)):
    # print(instructions_counter)
    max_length = 0
    max_waypoint = ''
    for waypoint, counts in instructions_counter.items():
        if counts == 0:
            continue
        length = path_length[new_sequence[i-1]+waypoint]
        if length > max_length:
            max_waypoint = waypoint
            max_length = max(length, max_length)
    total_max_length += max_length
    instructions_counter[max_waypoint] -= 1
    new_sequence[i] = max_waypoint

# print(new_sequence)

print('p2 solution: ', total_max_length)
