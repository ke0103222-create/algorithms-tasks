import sys

sys.setrecursionlimit(20000)


def combine_sorted_parts(left_part, right_part):
    combined = []
    left_pos = right_pos = 0
    while left_pos < len(left_part) and right_pos < len(right_part):
        if left_part[left_pos] <= right_part[right_pos]:
            combined.append(left_part[left_pos])
            left_pos += 1
        else:
            combined.append(right_part[right_pos])
            right_pos += 1
    combined.extend(left_part[left_pos:])
    combined.extend(right_part[right_pos:])
    return combined


def sort_by_merging(elements):
    if len(elements) < 2:
        return elements
    split_point = len(elements) // 2
    return combine_sorted_parts(sort_by_merging(elements[:split_point]), sort_by_merging(elements[split_point:]))


def split_around_pivot(elements, start, end):
    pivot_value = elements[end]
    smaller_end = start - 1
    for scan_pos in range(start, end):
        if elements[scan_pos] <= pivot_value:
            smaller_end += 1
            elements[smaller_end], elements[scan_pos] = elements[scan_pos], elements[smaller_end]
    elements[smaller_end + 1], elements[end] = elements[end], elements[smaller_end + 1]
    return smaller_end + 1


def sort_by_partitioning(elements, start=0, end=None):
    if end is None:
        end = len(elements) - 1
    if start < end:
        pivot_index = split_around_pivot(elements, start, end)
        sort_by_partitioning(elements, start, pivot_index - 1)
        sort_by_partitioning(elements, pivot_index + 1, end)
    return elements


if __name__ == "__main__":
    print(sort_by_merging([6, 5, 3, 1, 8, 7, 2, 4]))
    print(sort_by_partitioning([2, 8, 7, 1, 3, 5, 6, 4]))

    demo_values = [3, 8, 2, 5, 1, 4, 7, 6]
    pivot_index = split_around_pivot(demo_values, 0, len(demo_values) - 1)
    print("partition:", demo_values, "q =", pivot_index + 1)
