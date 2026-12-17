# Day 7 - Dependencies, Dictionaries, and Mathematical Modeling

Day 7 introduced several interesting concepts, from resolving dependencies between interconnected pieces of information to using symbolic mathematics to solve a system of equations. This document summarizes the Python concepts and problem-solving techniques explored throughout both parts.

## 1. Exploring Relationships Between Locations

In Day 7, location instructions described relationships between different locations. Some locations had known coordinates, while others could be described relative to one or more existing locations.

Rather than processing every instruction independently, I started with a specific location (`SHOVEL`) and explored the other locations connected to it.

This is an example of **graph traversal**.

A graph provides a way to represent relationships between connected items:

- **Nodes:** Individual locations.
- **Edges:** Relationships connecting locations.
- **Starting node:** The location from which exploration begins.
- **Visited set:** Locations that have already been explored.

### Basic example

A simple way to explore connected locations is to maintain a collection of locations waiting to be explored and a set of locations already visited.

```python
# Track explored locations and locations waiting to be investigated
explored = set()
to_explore = ["A"]

while to_explore:
    # Get the next location to investigate
    current = to_explore.pop()

    # Avoid exploring the same location twice
    if current not in explored:
        explored.add(current)

        # Add connected locations for further exploration
        # to_explore.extend(connections[current])
```

### Key concepts

- **Graph traversal:** Exploring nodes and their connections systematically.
- **Starting node:** The location where exploration begins.
- **Visited set:** Preventing repeated exploration.
- **Search frontier:** Tracking locations waiting to be explored.

Graph traversal has several variations, including Depth-First Search (DFS) and Breadth-First Search (BFS). The choice of data structure and processing order affects how nodes are explored.

### Useful references

- [Graph Traversal Algorithms Explaind](https://www.puppygraph.com/blog/graph-traversal)

## 2. Python Dictionaries: `dict()` vs. `defaultdict()`

A regular dictionary stores key-value pairs. However, accessing a key that does not exist raises a `KeyError`.

Python's `defaultdict`, available through the `collections` module, provides an alternative by automatically creating a default value for missing keys.

### Regular dictionary

```python
# Create an empty dictionary
locations = {}

# Initialize a key before appending values
if "A" not in locations:
    locations["A"] = []

locations["A"].append("B")
```

### Using defaultdict

```python
from collections import defaultdict

# Automatically create an empty list for missing keys
locations = defaultdict(list)

# No need to initialize the key manually
locations["A"].append("B")
```

### Common default factories

| Factory | Default value | Typical use              |
| ------- | ------------- | ------------------------ |
| `int`   | `0`           | Counting                 |
| `list`  | `[]`          | Grouping values          |
| `set`   | `set()`       | Collecting unique values |
| `dict`  | `{}`          | Nested dictionaries      |

### Example: Counting occurrences

```python
from collections import defaultdict

counts = defaultdict(int)

# Each new key starts at zero
for item in ["A", "B", "A", "C", "A"]:
    counts[item] += 1

print(dict(counts))
# {'A': 3, 'B': 1, 'C': 1}
```

**Key takeaway:** `defaultdict` is useful when collecting, grouping, or counting values under dynamically created keys.

### Useful reference

- [Python `collections.defaultdict` Documentation](https://docs.python.org/3/library/collections.html#collections.defaultdict)

## 3. Python String Manipulation

Parsing instructions was another important part of Day 7. Python provides several built-in string methods that make it easier to transform raw text into structured information.

| Method         | Purpose                                           | Example                    |
| -------------- | ------------------------------------------------- | -------------------------- |
| `.split()`     | Divide a string into pieces                       | `"A B".split()`            |
| `.partition()` | Divide around the first occurrence of a separator | `"A is B".partition("is")` |
| `.replace()`   | Replace part of a string                          | `"A-B".replace("-", " ")`  |
| `.strip()`     | Remove surrounding whitespace                     | `" A ".strip()`            |

### Examples

```python
# split(): Return a list of separated elements
text = "A B C"
parts = text.split()
# ['A', 'B', 'C']

# partition(): Return three parts around a separator
text = "A is B"
before, separator, after = text.partition("is")
# ('A ', 'is', ' B')

# replace(): Replace matching characters or substrings
text = "A-B-C"
result = text.replace("-", " ")
# 'A B C'

# strip(): Remove whitespace from both ends
text = "  Hello  "
result = text.strip()
# 'Hello'
```

**Key takeaway:** String manipulation is often the first step when converting unstructured input into data that can be processed programmatically.

### Useful reference

- [Python String Methods Documentation](https://docs.python.org/3/library/stdtypes.html#string-methods)

## 4. Coordinate Calculations and Mathematical Relationships

Working with coordinates introduced another way to represent and organize information.

Python tuples provide a convenient way to store coordinate pairs, while dictionaries associate those coordinates with meaningful identifiers.

### Representing coordinates

```python
# Store coordinates as tuples inside a dictionary
coordinates = {
    "A": (10, 20),
    "B": (15, 25)
}

# Unpack coordinate values
x, y = coordinates["A"]

print(x)  # 10
print(y)  # 20
```

### Basic coordinate operations

```python
# Retrieve two coordinate pairs
x1, y1 = coordinates["A"]
x2, y2 = coordinates["B"]

# Calculate the difference between coordinates
dx = x2 - x1
dy = y2 - y1
```

The important idea is to translate relationships described in words into mathematical operations.

For example, coordinate problems can involve:

- Adding or subtracting coordinate values.
- Calculating differences between points.
- Finding midpoints.
- Representing unknown coordinates using variables.

### Useful reference

- [Khan Academy: Midpoint Formula](https://www.khanacademy.org/math/geometry/hs-geo-analytic-geometry/hs-geo-midpoint/a/midpoint-formula)

## 5. SymPy and Systems of Simultaneous Linear Equations

Part 2 introduced SymPy, a Python library for symbolic mathematics.

Instead of calculating unknown values manually, we can represent mathematical relationships as equations and ask SymPy to solve them.

### Defining symbolic variables

```python
import sympy as sp

# Define symbolic variables
x, y = sp.symbols("x y")

# Construct two equations
eq1 = sp.Eq(x + y, 10)
eq2 = sp.Eq(x - y, 2)

# Solve the system of equations
result = sp.solve((eq1, eq2), (x, y))

print(result)
# {x: 6, y: 4}
```

### Understanding the process

1. Define symbolic variables for unknown values.
2. Express known relationships as mathematical equations.
3. Collect the equations into a system.
4. Use `sp.solve()` to find the unknown values.

### Useful references

- [SymPy Documentation](https://docs.sympy.org/latest/index.html)
- [Solving Systems of Equations](https://docs.sympy.org/latest/guides/solving/solve-system-of-equations-algebraically.html)

**Key takeaway:** Symbolic mathematics allows us to represent a problem at a higher level of abstraction. Rather than implementing every calculation ourselves, we can describe the mathematical relationships and use an existing library to solve them.

## Final Reflection

Day 7 demonstrated how different concepts can come together when solving a complex problem. Exploring relationships between locations helped organize the problem, Python data structures helped manage information, and symbolic mathematics provided another way to approach unknown values.
