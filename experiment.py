import random
import time

from insertion_sort import sort_by_insertion

INPUT_LENGTHS = [100, 500, 1000, 2000, 3000, 4000, 5000]


def make_test_arrays(length):
    return {
        "sorted": list(range(length)),
        "reversed": list(range(length, 0, -1)),
        "random": [random.randint(0, 10000) for _ in range(length)],
    }


def measure_one_case(source_values):
    working_copy = list(source_values)
    start_time = time.perf_counter()
    comparisons, moves = sort_by_insertion(working_copy)
    duration_ms = (time.perf_counter() - start_time) * 1000
    assert working_copy == sorted(source_values)
    return comparisons, moves, duration_ms


def run_experiment():
    print(f"{'n':<6}{'input':<10}{'comparisons':<14}{'shifts':<12}time (ms)")
    for length in INPUT_LENGTHS:
        for input_type, source_values in make_test_arrays(length).items():
            comparisons, moves, duration = measure_one_case(source_values)
            print(f"{length:<6}{input_type:<10}{comparisons:<14}{moves:<12}{duration:.2f}")
        print()


if __name__ == "__main__":
    run_experiment()
