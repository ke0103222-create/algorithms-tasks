file_sizes = [3, 5, 7, 9]
overall_cost = 0

while len(file_sizes) > 1:
    file_sizes.sort()
    smallest = file_sizes[0]
    second_smallest = file_sizes[1]
    merge_cost = smallest + second_smallest
    print(smallest, "+", second_smallest, "=", merge_cost)
    overall_cost = overall_cost + merge_cost
    file_sizes = file_sizes[2:]
    file_sizes.append(merge_cost)

print("total =", overall_cost)
