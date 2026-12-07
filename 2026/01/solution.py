from collections import Counter

with open('input.txt') as f:
    ids = f.readlines()
    ids = [int(i) for i in ids]

sorted_ids = [tup[0] for tup in Counter(ids).most_common()]

solution1 = sorted_ids[0] * sorted_ids[1] * sorted_ids[2]
solution2 = sorted_ids[-1] * sorted_ids[-2] * sorted_ids[-3]

print('p1 solution: ', solution1)
print('p2 solution: ', solution2)
