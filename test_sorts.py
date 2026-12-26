import random

from sorts import sort_by_merging, sort_by_partitioning

test_inputs = [
    [],
    [1],
    [2, 1],
    [5, 5, 5, 5],
    [3, 1, 2, 3, 1],
    [1, 2, 3, 4, 5, 6],
    [6, 5, 4, 3, 2, 1],
]
test_inputs += [
    [random.randint(-100, 100) for _ in range(random.randint(0, 100))]
    for _ in range(100)
]

for test_input in test_inputs:
    correct_order = sorted(test_input)
    assert sort_by_merging(list(test_input)) == correct_order, test_input
    assert sort_by_partitioning(list(test_input)) == correct_order, test_input

print("all tests passed")
