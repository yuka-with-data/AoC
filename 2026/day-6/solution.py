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
import math

# -----------------------------------------
#              PART 1
# -----------------------------------------

with open("input-1.txt") as file:
    data = file.read().strip().splitlines()
print("Data loaded:", len(data))

# Convert input data into dict
connections = {}

"""
connections = {
    5: [7, 6, 2],
    7: [8, 5],
    1521: [1587, 446],
    313: [1376, 1352],
    ...
}
 """

for line in data:
    parts = line.split("-")
    # First element is the key; remaining elements are connections
    key = int(parts[0])
    # Split the connection string by commas
    parts = parts[1].split(",")
    values = []

    for x in parts:
        values.append(int(x))

    connections[key] = values
# print(connections)

# Investimage node data
# Count dict nodes
all_nodes = set(connections.keys())
# Collect all connected node IDs
connected_nodes = set()
for neighbors in connections.values():
    connected_nodes.update(neighbors)
# Combine both collections
all_nodes.update(connected_nodes)
# Calculate grid dimentions
total_nodes = len(all_nodes)
grid_size = math.isqrt(total_nodes)
# Debug Print
print("Dictionary nodes:", len(connections))
print("Connected nodes:", len(connected_nodes))
print("Missing keys:", connected_nodes - set(connections.keys()))
print("Total unique light IDs:", total_nodes)
print("Grid size:", grid_size)
print("Perfect square:", grid_size * grid_size == total_nodes)

# Grid Position
"""
Corner - 2 neighbors
Edge (Not corner) - 3 neighbors
Interior - 4 neighbors
 """

# Calcualte degree counts
# Initialize degree for every node
degree_counts = {node: 0 for node in all_nodes}

# Count connections from both directions
for node, neighbors in connections.items():
    for neighbor in neighbors:
        degree_counts[node] += 1
        degree_counts[neighbor] += 1
print(f"Degree Counts: {degree_counts}")

# Count how many nodes have each degree
degree_distribution = {}
for node, degree in degree_counts.items():
    degree_distribution[degree] = degree_distribution.get(degree, 0) + 1
print(degree_distribution)

# Find nodes with degree 2
corners = []
for node, degree in degree_counts.items():
    if degree == 2:
        corners.append(node)
print(f"Corners: {corners}")
for corner in corners:
    print(corner, connections.get(corner))

for corner in corners:
    neighbor = connections[corner][0]
    print(neighbor, degree_counts[neighbor])

# Investigate connections of corner neighbors
for corner in corners:
    neighbor = connections[corner][0]

    # Get the neighbor's connections safely
    next_neighbors = connections.get(neighbor, [])
