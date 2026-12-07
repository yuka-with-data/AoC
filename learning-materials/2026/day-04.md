# Day 4 - Python Concepts

## 1. `enumerate()`

Iterate over a sequence while keeping track of both the index and value.

```py
for index, char in enumerate(data):
    print(index, char)
```

## 2. Modulo Operator (%)

Calculate the remainder of a division. Useful for mapping positions in a repeating pattern.

```py
pattern_index = index % pattern_length
```

## 3. Dictionary as a Lookup Table

Use key-value pairs to associate each pattern position with its assigned color.

```py
pattern = {}

if pattern_index not in pattern:
    pattern[pattern_index] = char
```

## 4. Nested Loops and Validation

Use nested loops to test candidate pattern lengths and validate each candidate against the barcode.

```py
for pattern_length in range(1, len(data) + 1):
    for index, char in enumerate(data):
        # Validate pattern
        pass
```

## 5. String Methods: `read()` and `replace()`

- `read()`: Read the entire file as one string.
- `replace()`: Replace or remove specified characters.

```py
data = file.read().replace("\n", "")
```

## Key Takeaway

Combining `enumerate()`, dictionaries, and modulo arithmetic makes it easier to track and validate repeating patterns. Reusing the Part 1 logic for Part 2 also demonstrated how a small change in input structure can extend an existing solution.
