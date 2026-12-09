# Day 5 - Python Concepts & Learning Notes

Day 5 introduces several useful Python concepts around iteration, data structures, and type conversion.

## 1. `itertools.product()`

`product()` generates [Certesian products](https://en.wikipedia.org/wiki/Cartesian_product) of input iterables. The repeat parameter controls how many times the input is repeated.

```py
from itertools import product

buttons = ["A", "B", "C"]

# Generate ordered sequences of length 2
for sequence in product(buttons, repeat=2):
    print(sequence)
```

Useful when exploring different combinations of choices.

## 2. Nested Loops vs. While Loops

Nested loops are useful when the number of iterations is known or controlled by a fixed range.

```py
for i in range(3):
    for j in range(2):
        print(i, j)
```

`while` loops continue as long as condition remains true.

```py
numbers = [1, 2, 3]

while numbers:
    current = numbers.pop()
    print(current)
```

An empty list evaluates to `False`, so the loop stops when there are no more items.

## 3. Lists and Sets: `append()`, `add()`, and `pop()`

Python lists and sets have different purposes and methods.

| Method | Data Structure | Purpose |
| --- | --- | --- |
| `append()` | List | Adds an item to the end. |
| `add()` | Set | Adds a unique element. |
| `pop()` | List/Set | Removes and returns an item. |

### Examples

```py
# List
numbers = [1, 2]
numbers.append(3)

# Retrieve and remove the last item
value = numbers.pop()

# Set
unique_numbers = {1, 2}
unique_numbers.add(3)
unique_numbers.add(3)  # No duplicate is added
```

Note: `list.pop()` removes the last item by default, while set.pop() removes an arbitary element.

## 4. Type Conversion: `str()` and `int()`

Python operations sometimes require different data types.

```py
number = 123

# Integer to string
text = str(number)

# String to integer
number = int(text)
```

For example, appending a digit to an existing number requires string concatenation:

```py
current_num = 12
digit = "3"

current_num = int(str(current_num) + digit)

# Result: 123
```

>[!NOTE]
>`+` behaves differently depending on the data types involved.

## 5. Working with Octal Numbers: `oct()`

Python's built-in `oct()` function converts an integer into its octal representation.

```py
number = 10

octal_number = oct(number)

print(octal_number)     # 0o12
print(type(octal_number))  # <class 'str'>
```

To remove the 0o prefix:

```py
octal_number = oct(number)[2:]

# Result: "12"
```

>[!IMPORTANT]
> `oct()` returns a string, not an integer.

## Key Takeaway

Choosing the right loop and data structure makes a big difference when solving problems involving repeated operations and exploration. Understanding what each Python method returns, and when to convert between data types, helps prevent unexpected behavior.
