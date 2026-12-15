""" Day 7 - Solutions """

# -----------------------------------------
#              PART 1
# -----------------------------------------
from collections import defaultdict

# Load the input data
with open("input-1.txt") as file:
    data = file.read().splitlines()
#print(data)

def parse_instruction(string):
    """
    - X is at 123,456
    - Y is -2,+8 from X
    - Z is between X and Y

     Accepts one string.
     Identifies which one of the three patterns it matches.
     Extracts the relevant information.
     Returns the parsed result.
       """

    if "is at" in string:
        st = string.split("is at")
        location = st[0].strip()
        coordinates = st[1].strip()
        xy = coordinates.split(",")
        x = int(xy[0])
        y = int(xy[1])

        #print(f"at, {location}, {x}, {y}")
        return ("at", location, x, y)

    elif "from" in string:
        st = string.split("from")
        from_location = st[1].strip()
        coordinates = st[0].strip().split("is")
        location = coordinates[0].strip()
        xy = coordinates[1].strip().split(",")
        x = int(xy[0])
        y = int(xy[1])

        #print("from", location, x, y, from_location)
        return ("from", location, x, y, from_location)

    elif "between" in string:
        st = string.split("is between")
        location = st[0].strip()
        xy = st[1].strip().split("and")
        first = xy[0].strip()
        second = xy[1].strip()

        #print("between", location, first, second)
        return ("between", location, first, second)


# Build location dictionary
locations = defaultdict(list)
#print(locations)

for row in data:
    parsed = parse_instruction(row)

    # Storing locations dictionary
    key = parsed[1]
    value = (parsed[0],) + parsed[2:]

    locations[key].append(value)

# Set up for Dependency Search
to_explore = ["SHOVEL"] # SHOVEL is the starting point
explored = set() # Location already investigated

while to_explore:
    """
     Take one location from to_explore
     If location has already been explored:
        Skip it
     Look up its instruction in locations
     Mark locations as explored
     If instruction type is "at"
        No further dependencies to investigate
     Elif instruction type is "from"
        Add the referenced location to to_explore
     Elif instruction type is "between"
        Add both referenced locations to to_explore
       """

    # Take one location from to_explore
    location = to_explore.pop()

    if location in explored:
        continue

    explored.add(location)

    # Check every instruction associated with this location
    for loc_info in locations[location]:

        if loc_info[0] == 'between':
            to_explore.append(loc_info[1])
            to_explore.append(loc_info[2])

        elif loc_info[0] == 'from':
            to_explore.append(loc_info[3])

        elif loc_info[0] == 'at':
            pass

print("Explored locations:", len(explored))
print("Missing locations:", explored - locations.keys())

# Coordinate calculation loop

coordinates = {}

while len(coordinates) < len(explored):

    print("Resolved:", len(coordinates), "/", len(explored))
    progress = False

    for loc in explored:

        # Check every instruction for this location
        for instruction in locations[loc]:

            if instruction[0] == "at":
                candidate = (instruction[1], instruction[2])

            elif instruction[0] == "from":
                _, x_offset, y_offset, reference = instruction

                if reference not in coordinates:
                    continue

                ref_x, ref_y = coordinates[reference]
                candidate = (ref_x + x_offset, ref_y + y_offset)

            elif instruction[0] == "between":
                _, first, second = instruction

                if first not in coordinates or second not in coordinates:
                    continue

                first_x, first_y = coordinates[first]
                second_x, second_y = coordinates[second]

                mid_x = (first_x + second_x) / 2
                mid_y = (first_y + second_y) / 2

                candidate = (mid_x, mid_y)

                if mid_x % 1 != 0 or mid_y % 1 != 0:
                    print(f"Fractional midpoint: {loc}, {mid_x}, {mid_y}")

            # Store the first calculated coordinate
            if loc not in coordinates:
                coordinates[loc] = candidate
                progress = True

            # Check whether another instruction agrees
            elif coordinates[loc] != candidate:
                print(f"Coordinate mismatch: {loc}")
                print(coordinates[loc], candidate)

    if not progress:
        print("No more progress possible.")
        break

print("Resolved locations:", len(coordinates))
print("SHOVEL Location:", coordinates["SHOVEL"])
