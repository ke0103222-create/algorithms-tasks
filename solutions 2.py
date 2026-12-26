adjacency = {1: [2, 3], 2: [1, 4], 3: [1, 4], 4: [2, 3, 5], 5: [4]}

distance = {1: 0}
visit_order = [1]
waiting_line = [1]
while len(waiting_line) > 0:
    current_node = waiting_line.pop(0)
    for neighbor in adjacency[current_node]:
        if neighbor not in distance:
            distance[neighbor] = distance[current_node] + 1
            visit_order.append(neighbor)
            waiting_line.append(neighbor)

print("BFS order:", visit_order)
print("distances:", distance)

directed_graph = {1: [2, 3], 2: [4], 3: [4], 4: [5], 5: []}

discovery_time = {}
finish_time = {}
clock = 0
completion_order = []

def depth_first_search(current_node):
    global clock
    clock += 1
    discovery_time[current_node] = clock
    for neighbor in directed_graph[current_node]:
        if neighbor not in discovery_time:
            depth_first_search(neighbor)
    clock += 1
    finish_time[current_node] = clock
    completion_order.append(current_node)

depth_first_search(1)
for current_node in [1, 2, 3, 4, 5]:
    print(current_node, discovery_time[current_node], "/", finish_time[current_node])

completion_order.reverse()
print("topological order:", completion_order)
