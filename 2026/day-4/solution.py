"""
 Day 4: Solutions

rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???

"""

# -----------------------------------------
#              PART 1
# -----------------------------------------

with open("input-1.txt") as file:
    data = file.read().strip().splitlines()
# print("Data loaded:", len(data))

total_number = 0

for row in data:
    # Iterate through candidate pattern lengths
    for pattern_length in range(1, len(row) + 1):

        # Store colors assigned to each pattern position
        pattern = {}
        valid = True

        # Inspect each barcode character
        for index, char in enumerate(row):
            # Check if the character is a valid barcode character in ascending order
            if char == "?":
                continue  # Skip unknown characters
            # Calculate the index in the repeating pattern
            pattern_index = index % pattern_length

            # Check whether this pattern position already has a color
            if pattern_index not in pattern:
                pattern[pattern_index] = char
            else:
                if pattern[pattern_index] != char:
                    valid = False
                    break

        # If valid, add pattern_length to total_number
        if valid:
            total_number += pattern_length
            break

print(f"Part 1: Total number of required instructions - {total_number}")


# -----------------------------------------
#              PART 2
# -----------------------------------------

with open("input-1.txt") as file:
    data2 = file.read().replace("\n", "")
# print(data2)

total_number_part_2 = 0

# Iterate through candidate pattern lengths
for pattern_length in range(1, len(data2) + 1):

    # Store colors assigned to each pattern position
    pattern = {}
    valid = True

    # Inspect each barcode character
    for index, char in enumerate(data2):
        # Check if the character is a valid barcode character in ascending order
        if char == "?":
            continue  # Skip unknown characters
        # Calculate the index in the repeating pattern
        pattern_index = index % pattern_length

        # Check whether this pattern position already has a color
        if pattern_index not in pattern:
            pattern[pattern_index] = char
        else:
            if pattern[pattern_index] != char:
                valid = False
                break

    # If valid, add pattern_length to total_number
    if valid:
        total_number_part_2 += pattern_length
        break

print(f"Part 2: {total_number_part_2}")
