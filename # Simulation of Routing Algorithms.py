# Simulation of Routing Algorithms
# Dijkstra Algorithm

import heapq

graph = {
    'A': {'B': 2, 'C': 1, 'D': 4},
    'B': {'A': 2, 'C': 2, 'E': 7},
    'C': {'A': 1, 'B': 2, 'D': 3, 'E': 3, 'F': 2},
    'D': {'A': 4, 'C': 3, 'F': 5},
    'E': {'B': 7, 'C': 3, 'F': 1},
    'F': {'C': 2, 'D': 5, 'E': 1}
}

def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0

    priority_queue = [(0, start)]
    previous = {}

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_node
                heapq.heappush(priority_queue,
                               (distance, neighbor))

    return distances, previous


def shortest_path(previous, start, end):
    path = []

    while end != start:
        path.append(end)
        end = previous[end]

    path.append(start)
    path.reverse()

    return path


print("===== ROUTING ALGORITHM SIMULATOR =====")

source = input("Enter Source Node (A-F): ").upper()
destination = input("Enter Destination Node (A-F): ").upper()

distances, previous = dijkstra(graph, source)

path = shortest_path(previous, source, destination)

print("\n===== SIMULATION RESULT =====")
print("Source:", source)
print("Destination:", destination)
print("Shortest Path:", " -> ".join(path))
print("Total Cost:", distances[destination])

print("\n===== PERFORMANCE ANALYSIS =====")
print("Total Nodes:", len(graph))
print("Total Links:", 9)
print("Algorithm Used: Dijkstra")
input("\nPress Enter to exit...")