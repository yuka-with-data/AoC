"""
Advent of Code 2026 - Day 2

Color sequence:
roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...

Example program:
vbgyor - would travel a total distance of 30

"""

from collections import Counter

# -----------------------------------------
#              PART 1
# -----------------------------------------

# Load input file
with open("input-1.txt") as file:
    data = file.read().strip()

sequence = "roygbv" # Red, Orange, Yellow, Green, Blue, Violet
# r=0, o=1, y=2, g=3, b=4, v=5

# Initialize the variables
position = 0
total_distance = 0

for program in data:
    # Get the robot's current color using modulo
    color = position % len(sequence) # numeric representation of the color
    # Find the index of requested color in the sequence
    requested_color = sequence.index(program)
    # Calculate the distance to travel
    if requested_color > color:
        # if the requested color is ahead in the sequence
        distance = requested_color - color
    elif requested_color == color:
        # if the requested color is the same as the current color
        distance = 6
    else:
        # if the requested color is behind in the sequence
        distance = len(sequence) - color + requested_color

    # Update the total distance and position
    position += distance
    total_distance += distance

print(f"Part 1 - The total distance is: {total_distance}")


# -----------------------------------------
#              PART 2
# -----------------------------------------

frequency = Counter(data)
# print(frequency)
position = 0
total_distance = 0

# Determine the robot's current color
current_color = sequence[position % len(sequence)]

# Based on available colors in input, create a distance matrix
# Figure out the distance between each color in the sequence

# Define the priority order for each color
priorities = {
    # each key represents the robot's current color,
    # and the list represents the preferred instruction order.
    "r": ["r", "v", "g", "y", "o"],
    "o": ["o", "r", "v", "g", "y"],
    "y": ["y", "o", "r", "v", "g"],
    "g": ["g", "y", "o", "r", "v"],
    "v": ["v", "g", "y", "o", "r"]
}

while sum(frequency.values()) > 0:
    # Look up the priority list
    choices = priorities[current_color]
    # print(f"Current color: {current_color}, Choices: {choices}")

    # Iterate through choices and find the first color,
    # whose remaining frequency is greater than zero
    selected_color = None

    for color in choices:
        if frequency[color] > 0:
            selected_color = color
            frequency[color] -= 1
            break

    selected_index = sequence.index(selected_color)
    current_index = sequence.index(current_color)

    # Calculate the distance to travel
    if selected_index > current_index:
        # if the requested color is ahead in the sequence
        distance = selected_index - current_index
    elif selected_index == current_index:
        # if the requested color is the same as the current color
        distance = 6
    else:
        # if the requested color is behind in the sequence
        distance = len(sequence) - current_index + selected_index

    # Update the total distance and position, and current color.
    position += distance
    current_color = sequence[position % len(sequence)]
    total_distance += distance

print(f"Part 2 - The total distance is: {total_distance}")
