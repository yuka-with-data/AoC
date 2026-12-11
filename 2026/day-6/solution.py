"""
 Day 6 - Solutions

 Example input:
    1570-1603
    44-1508
    253-668
    901-367,323
    1521-1587,446
    ...
"""

from collections import defaultdict, deque

# -----------------------------------------
#              PART 1
# -----------------------------------------

# Load the input data
with open("input-1.txt") as file:
    data = file.read().splitlines()

# Build the graph
connections = defaultdict(set)
# defaultdict: a dict subclass that automatically provides a default value when a key doesn't exist

for line in data:
    node, neighbors = line.strip().split("-")
    node = int(node)

    for neighbor in neighbors.split(","):
        neighbor = int(neighbor)

        # Store conenctions in both directions
        connections[node].add(neighbor)
        connections[neighbor].add(node)

# Debug
print("Total nodes:", len(connections))
# print(connections)

# ---- Solution Logic -----
# Find the four corners (node with 2 connections)
corners = [
    node for node, neighbors in connections.items()
    if len(neighbors) == 2
]
print("Corners:", corners)

# -------------------------------

# Define Breadth-first search to calculate shortest distances
def bfs(start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor in connections[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    # print(f"Distances:", distances)
    return distances


# Calculate distances from each corner
corner_distances = [bfs(corner) for corner in corners]

# Debug: inspect distances from the first corner
# print("First corner distances:", corner_distances[0])


# Find the node with the smallest maximum distance
result = {}

for node in connections:
    max_distance = max(
        distances[node] for distances in corner_distances
    )

    result[node] = max_distance

# Find the node with the minimum maximum distance
answer = min(result, key=result.get)

print("Part 1 answer:", answer)
