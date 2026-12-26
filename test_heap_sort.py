import random

from heap_sort import create_max_heap, insert_into_heap, sort_with_heap

test_inputs = [
    [],
    [1],
    [2, 1],
    [4, 4, 4, 4],
    [3, 1, 2, 3, 1],
    [1, 2, 3, 4, 5, 6],
    [6, 5, 4, 3, 2, 1],
]
test_inputs += [
    [random.randint(-100, 100) for _ in range(random.randint(0, 100))]
    for _ in range(100)
]

for test_input in test_inputs:
    assert sort_with_heap(list(test_input)) == sorted(test_input), test_input

assert create_max_heap([3, 9, 2, 1, 4, 5]) == [9, 4, 5, 1, 3, 2]
assert insert_into_heap([16, 14, 10, 8, 7, 9, 3], 15) == [16, 15, 10, 14, 7, 9, 3, 8]

print("all tests passed")
