# Day 6 – Python Concepts & Learning Notes

This challenge introduced several useful Python tools and graph concepts that are worth keeping as a quick reference.

## 1. Python Collections

### `defaultdict`

Automatically initializes missing dictionary keys with a default value.

```python
from collections import defaultdict

# Automatically creates an empty list
connections = defaultdict(list)

connections[5].append(7)
connections[5].append(6)

# {5: [7, 6]}
```

### `deque`

A double-ended queue that supports efficient insertion and removal from both ends.

```python
from collections import deque

queue = deque([1, 2, 3])

queue.append(4)     # Add to the right
queue.appendleft(0) # Add to the left

queue.popleft()     # Remove from the left
queue.pop()         # Remove from the right
```

## 2. Graph Fundamentals

### Nodes and Edges

Nodes represent individual elements, while edges represent connections between them.

```python
# Node 5 connects to nodes 7, 6, and 2
connections = {
    5: [7, 6, 2],
    7: [8, 5]
}
```

### Degree

The number of connections a node has.

```python
# Count connections for each node
degree = {
    node: len(neighbors)
    for node, neighbors in connections.items()
}
```

### Degree Distribution

Counts how many nodes have a particular degree.

```python
degree_distribution = {}

for value in degree.values():
    degree_distribution[value] = (
        degree_distribution.get(value, 0) + 1
    )
```

### BFS (Breadth-First Search)

A graph traversal algorithm used to explore connections and find the shortest paths in an unweighted graph.

```python
from collections import deque

def bfs(start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor in connections[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances
```

## 3. Problem-Solving Takeaway

Explore the data structure first, identify useful patterns, and break the problem into smaller pieces before implementing the solution.

