""" Advent of Code 2026 - Day 1 """

from collections import Counter
import math

# -----------------------------------------
#              PART 1
# -----------------------------------------

# Load input
with open("input-1.txt") as file:
    data = [int(line.strip()) for line in file.readlines()]

# Count occurrences of each number
counts = Counter(data)
# print(counts)

# Get the three most common numbers in the list
top_three = counts.most_common(3)
top_three_list = [item[0] for item in top_three]
# print(top_three_list)

# Multiply the three most common numbers together
product = math.prod(top_three_list)
print(f"The product of the three most common numbers is: {product}")


# -----------------------------------------
#              PART 2
# -----------------------------------------

bottom_three = counts.most_common()[:-4:-1]
bottom_three_list = [item[0] for item in bottom_three]
# print(bottom_three_list)

product_bottom = math.prod(bottom_three_list)
print(f"The product of the three least common numbers is: {product_bottom}")
