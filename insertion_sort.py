def sort_by_insertion(values):
    num_comparisons = 0
    num_shifts = 0

    for index in range(1, len(values)):
        key_value = values[index]
        scan_pos = index - 1

        while scan_pos >= 0:
            num_comparisons += 1
            if values[scan_pos] <= key_value:
                break
            values[scan_pos + 1] = values[scan_pos]
            num_shifts += 1
            scan_pos -= 1

        values[scan_pos + 1] = key_value

    return num_comparisons, num_shifts


def show_insertion_steps(values):
    print("initial:", values)
    for index in range(1, len(values)):
        key_value = values[index]
        scan_pos = index - 1
        while scan_pos >= 0 and values[scan_pos] > key_value:
            values[scan_pos + 1] = values[scan_pos]
            scan_pos -= 1
        values[scan_pos + 1] = key_value
        print(f"pass {index} (key={key_value}) ->", values)


def print_case_counts(case_name, values):
    comparisons, moves = sort_by_insertion(values)
    print(f"{case_name} -> comparisons = {comparisons}, shifts = {moves}")


if __name__ == "__main__":
    print("Exercise: trace insertion sort")
    show_insertion_steps([6, 5, 3, 1, 8, 7, 2, 4])

    print("\nNumerical problem")
    print_case_counts("[4, 3, 2, 1]", [4, 3, 2, 1])
    print_case_counts("[1, 2, 3, 4]", [1, 2, 3, 4])

    growth_factor = 3000 // 1000
    print(f"n = 3000 -> {growth_factor}x bigger -> {growth_factor ** 2}x the time -> 2 * {growth_factor ** 2} = {2 * growth_factor ** 2} ms")
