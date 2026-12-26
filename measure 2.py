import math
import random
import time

import heap_sort as heap_module
from sorts import sort_by_merging, sort_by_partitioning


def measure_sort_time(sorting_function, values):
    working_copy = list(values)
    start_time = time.perf_counter()
    sorting_function(working_copy)
    return round(time.perf_counter() - start_time, 3)


def run_measurements():
    for length in [1000, 10000, 100000, 1000000]:
        values = [random.randint(0, 1000000) for _ in range(length)]

        heap_module.total_comparisons = 0
        heap_seconds = measure_sort_time(heap_module.sort_with_heap, values)
        heap_comparisons = heap_module.total_comparisons

        merge_seconds = measure_sort_time(sort_by_merging, values)
        quick_seconds = measure_sort_time(sort_by_partitioning, values)

        print(f"n = {length}")
        print(f"  heap: {heap_seconds} s  merge: {merge_seconds} s  quick: {quick_seconds} s")
        print(f"  heap sort comparisons: {heap_comparisons}  n log2 n: {round(length * math.log2(length))}")


if __name__ == "__main__":
    run_measurements()
