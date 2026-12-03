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
