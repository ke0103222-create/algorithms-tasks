import random

from insertion_sort import sort_by_insertion


def check_sorted_result(values):
    correct_order = sorted(values)
    sort_by_insertion(values)
    assert values == correct_order, values


preset_inputs = [
    [],
    [5],
    [2, 1],
    [3, 3, 3, 3],
    [1, 2, 3, 4, 5],
    [5, 4, 3, 2, 1],
]
for test_input in preset_inputs:
    check_sorted_result(test_input)

for _ in range(100):
    length = random.randint(0, 50)
    check_sorted_result([random.randint(-50, 50) for _ in range(length)])

# exact (comparisons, shifts) counts
assert sort_by_insertion([7, 3, 9, 2, 5]) == (8, 6)
assert sort_by_insertion([4, 3, 2, 1]) == (6, 6)
assert sort_by_insertion([1, 2, 3, 4]) == (3, 0)

print("all tests passed")
