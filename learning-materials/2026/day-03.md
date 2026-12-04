# Day 3 - Geometry & Python Concepts

## Mathematics

### 1. Midpoint Formula

Find the center point between two coordinates.

$$
M = \left(\frac{x_1+x_2}{2}, \frac{y_1+y_2}{2}\right)
$$

For grid cooridnates (row, column), calculate each coordinate independently.

## 2. Diagonal Properties of a Square

- Both diagonals have equal lengths.
- Both diagonals share the same midpoint.
- Both diagonals are perpendicular.

## 3. Squared Euclidian Distance

Compare distance without calculating square roots.

$$
d^2 = (x_2-x_1)^2 + (y_2-y_1)^2
$$

Equal squared distances indicate equal actual distances.

## 4. Vector Representation

Represent a line segment as a vector using coordinate differences.

$$
\vec{v} = (x_2-x_1,\ y_2-y_1)
$$

## 5. Dot Product

Determine whether two vectors are perpendicular.

$$
\vec{a}\cdot\vec{b} = a_xb_x + a_yb_y
$$

- Dot product = 0: perpendicular vectors.
- Positive: angle less than 90 degrees.
- Negative: angle greater than 90 degrees.

## Python Concepts

### 6. Dictionary as a Data Structure

Store and group related values using key-value pairs.

```py
midpoints = {}

midpoints.setdefault(midpoint, []).append(diagonal)
```

### 7. Set and Frozenset

- `set`: Mutable collection of unique elements.
- `frozenset`: Immutable collection of unique elements.

Useful for storing unique combinations and preventing duplicates.

### 8. Nested Loops and Combinations

Compare pairs without repeating the same combination.

```py
for i in range(len(items)):
    for j in range(i + 1, len(items)):
        # Compare unique pairs
        pass
```

### Key Takeaway

- Understanding the rules of geometry helps us check whether four points actually formed as a square using Python.
