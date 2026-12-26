total_comparisons = 0


def push_down(heap_values, heap_length, node):
    global total_comparisons
    while True:
        largest = node
        left_index = 2 * node + 1
        right_index = left_index + 1

        for child_index in (left_index, right_index):
            if child_index < heap_length:
                total_comparisons += 1
                if heap_values[child_index] > heap_values[largest]:
                    largest = child_index

        if largest == node:
            return
        heap_values[node], heap_values[largest] = heap_values[largest], heap_values[node]
        node = largest


restore_heap_property = push_down


def create_max_heap(elements):
    heap_length = len(elements)
    for start_index in reversed(range(heap_length // 2)):
        push_down(elements, heap_length, start_index)
    return elements


def sort_with_heap(elements):
    create_max_heap(elements)
    for end_index in range(len(elements) - 1, 0, -1):
        elements[0], elements[end_index] = elements[end_index], elements[0]
        push_down(elements, end_index, 0)
    return elements


def insert_into_heap(heap_values, new_value):
    heap_values.append(new_value)
    child_index = len(heap_values) - 1
    while child_index > 0:
        parent_index = (child_index - 1) // 2
        if heap_values[parent_index] >= heap_values[child_index]:
            break
        heap_values[parent_index], heap_values[child_index] = heap_values[child_index], heap_values[parent_index]
        child_index = parent_index
    return heap_values


if __name__ == "__main__":
    print("build max heap:", create_max_heap([3, 9, 2, 1, 4, 5]))

    example_heap = [16, 14, 10, 8, 7, 9, 3, 2, 4, 1]
    for round_number in (1, 2):
        end_index = len(example_heap) - round_number
        example_heap[0], example_heap[end_index] = example_heap[end_index], example_heap[0]
        push_down(example_heap, end_index, 0)
        print(f"after iteration {round_number}:", example_heap)

    print("insert 15:", insert_into_heap([16, 14, 10, 8, 7, 9, 3], 15))
