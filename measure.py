import random
import time

from sorts import sort_by_merging, sort_by_partitioning


def measure_sort_time(sorting_function, values):
    working_copy = list(values)
    start_time = time.perf_counter()
    sorting_function(working_copy)
    return round(time.perf_counter() - start_time, 3)


def run_comparison(heading, lengths, build_values):
    print(f"--- {heading} ---")
    for length in lengths:
        values = build_values(length)
        merge_seconds = measure_sort_time(sort_by_merging, values)
        quick_seconds = measure_sort_time(sort_by_partitioning, values)
        print(f"n = {length}  merge: {merge_seconds} s  quick: {quick_seconds} s")


if __name__ == "__main__":
    run_comparison("random data", [1000, 10000, 100000, 1000000],
            lambda length: [random.randint(0, 1000000) for _ in range(length)])
    run_comparison("sorted data", [1000, 2000, 4000],
            lambda length: list(range(length)))
    run_comparison("reversed data", [1000, 2000, 4000],
            lambda length: list(range(length, 0, -1)))
