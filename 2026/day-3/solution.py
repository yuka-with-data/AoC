""" Advent of Code 2026 - Day 3: Solution """

# -----------------------------------------
#              PART 1
# -----------------------------------------

with open("input-1.txt") as file:
    data = file.read().strip()
print("Data loaded:", len(data))

# Convert data into a 2D structure
grid = data.splitlines()
# print(grid)

# Initailize the variables
square_found = 0

# Keeping track of grid position
for row in range(len(grid)):
    for col in range(len(grid[row])):
        if grid[row][col] == "#":
            # Define the left corner of the square
            left_corner = (row, col)

            # Search for the right corners
            for next_col in range(col + 1, len(grid[row])):
                if grid[row][next_col] == "#":
                    # Define the right corner when found
                    right_corner = (row, next_col)

                    # Calculate the distance horizontally
                    distance = right_corner[1] - left_corner[1]

                    if row + distance < len(grid) and col + distance < len(grid[row]):
                        # Check if there is # in the same distance vertically (downwards)
                        if grid[row + distance][col] == "#":
                            # Check if there is # in the same distance in the right bottom corner
                            if grid[row + distance][col + distance] == "#":
                                square_found += 1

print(f"Part 1: {square_found}")

# -----------------------------------------
#              PART 2
# -----------------------------------------
rotated_found = 0
midpoints = {}

# 1. Build midpint dictionary
for row in range(len(grid)):
    for col in range(len(grid[row])):
        if grid[row][col] == "#":
            corner_1 = (row, col) # Define corner 1

            # Search for the second corner
            for row_2 in range(len(grid)):
                for col_2 in range(len(grid[row_2])):
                    if grid[row_2][col_2] == "#":
                        corner_2 = (row_2, col_2) # Define corner 2

                        # Avoid self-comparison and duplicate diagnal pairs
                        if corner_1 < corner_2:
                            mid_row = (corner_1[0] + corner_2[0]) / 2
                            mid_col = (corner_1[1] + corner_2[1]) / 2

                            midpoint = (mid_row, mid_col)

                            # Store the corner pair under its midpoint
                            if midpoint not in midpoints:
                                midpoints[midpoint] = []
                            midpoints[midpoint].append((corner_1, corner_2))
                            """
                            midpoints structure will look like:
                                {
                                    (3.0, 5.0): [((1, 2), (5, 8))],
                                    (6.0, 9.0): [((2, 4), (10, 14)), ((4, 12), (8, 6))],
                                    (10.0, 16.0): [((7, 9), (13, 23))]
                                }

                                """

# 2. Analyze midpoint dictionary for rotated squares

# Keep track of unique squares
found_squares = set()

for midpoint, pairs in midpoints.items():
    # Compare midpoints with multiple diagonal pairs
    if len(pairs) > 1:
        distances = []
        for corner_1, corner_2 in pairs:
            # Calculate squared diagonal length
            distance = (
                (corner_2[0] - corner_1[0])**2
            + (corner_2[1] - corner_1[1])**2
            )
            distances.append(distance)

        # debug print
        # print(f"Midpoint: {midpoint}, Distances: {distances}")
        # output: Midpoint: (6.0, 9.0), Distances: [200, 200]

        # Check if all distances are the same
        if len(distances) > 1:
            # Compare all possible combinations of diagonal lengths
            for i in range(len(distances)):
                for j in range(i + 1, len(distances)):
                    if distances[i] == distances[j]:
                        # Get the two diagonal pairs being compared
                        pair_1 = pairs[i]
                        pair_2 = pairs[j]
                        # Correct four corners
                        square = frozenset((
                            pair_1[0], pair_1[1], pair_2[0], pair_2[1]
                        ))
                        # Ensure the square has exactly 4 unique corners
                        if len(square) == 4:
                            # Calculate diagonal vectors
                            vector_1 = (
                                pair_1[1][0] - pair_1[0][0],
                                pair_1[1][1] - pair_1[0][1]
                            )

                            vector_2 = (
                                pair_2[1][0] - pair_2[0][0],
                                pair_2[1][1] - pair_2[0][1]
                            )

                            # Check whether diagonals are perpendicular
                            dot_product = (
                                vector_1[0] * vector_2[0]
                                + vector_1[1] * vector_2[1]
                            )

                            if dot_product == 0:
                                # Check if the square has already been found: duplicates
                                if square not in found_squares:
                                    found_squares.add(square)
                                    rotated_found += 1

print(f"Part 2: {rotated_found}")

