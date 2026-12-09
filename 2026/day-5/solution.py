""" Day 5 - Solutions """

from itertools import product

# -----------------------------------------
#              PART 1
# -----------------------------------------

with open("input-1.txt") as f:
    data = f.read().strip()
# print(data)

# Build the dictionary from the input data
buttons = {
    index: button.strip("[]")
    for index, button in enumerate(data.split())
}
# print(buttons)
"""
{
    0: '*9',
    1: '7',
    2: '0->2',
    3: '*6',
    etc...
}
 """

unique_numbers = set() # set() automatically stores unique values.

# for the sequence length of 1, 2, 3
for length in (1,2,3):
    # Generate ordered sequences of button selections
    for sequence in product(buttons, repeat=length):

        # Track each calculated numbers
        current_num = 0

        for button_index in sequence:
            button = buttons[button_index]
            """
            # Iterate through availble buttons

            # Check button instruction
                - If *, multiply current number
                - If /, divide current number
                - If oct, convert to octal
                - If ->, replace digit
                - If bksp, remove rightmost digit

            # data type switches between int and str
            """

            if "*" in button:
                multiplier = int(button[1:])
                current_num *= multiplier

            elif "/" in button:
                divider = int(button[1:])
                current_num = int(current_num)
                current_num //= divider # round down

            elif "oct" in button:
                oct_num = oct(int(current_num))[2:] # oct produces str
                current_num = int(oct_num) # Convert back to int

            elif "->" in button:
                source = button[0]
                replacement = button[3]

                current_num = str(current_num) # Conver to str
                current_num = int(current_num.replace(source, replacement))

            elif button.isdigit():
                current_num = int(str(current_num) + button)

            elif button == "bksp":
                # bksp logics
                current_num = str(current_num)

                if len(current_num) <= 1:
                    current_num = "0"
                    current_num = int(current_num)
                else:
                    current_num = int(current_num[:-1]) #Remove rightmost digit

            # print(f"Sequence: {sequence}, Button: {button}, Result: {current_num}")

        # Save the resulting number
        unique_numbers.add(int(current_num))
        # print(f"debug: unique numbers: {unique_numbers}")


total = sum(unique_numbers)
print(f"Part 1 Solution: {total}")


# -----------------------------------------
#              PART 2
# -----------------------------------------

unique_numbers = {0} # set() automatically stores unique values.
numbers_to_explore = [0]

while numbers_to_explore:
    current_num = numbers_to_explore.pop()
    original_num = current_num
    # print(f"Debug: Current Number - {current_num}")

    for button_index in buttons:
        current_num = original_num  # Reset for each button
        button = buttons[button_index]
        """
        # Iterate through availble buttons

        # Check button instruction
            - If *, multiply current number
            - If /, divide current number
            - If oct, convert to octal
            - If ->, replace digit
            - If bksp, remove rightmost digit

        # data type switches between int and str
        """

        if "*" in button:
            multiplier = int(button[1:])
            current_num *= multiplier

        elif "/" in button:
            divider = int(button[1:])
            current_num = int(current_num)
            current_num //= divider # round down

        elif "oct" in button:
            oct_num = oct(int(current_num))[2:] # oct produces str
            current_num = int(oct_num) # Convert back to int

        elif "->" in button:
            source = button[0]
            replacement = button[3]

            current_num = str(current_num) # Conver to str
            current_num = int(current_num.replace(source, replacement))

        elif button.isdigit():
            current_num = int(str(current_num) + button)

        elif button == "bksp":
            # bksp logics
            current_num = str(current_num)

            if len(current_num) <= 1:
                current_num = "0"
                current_num = int(current_num)
            else:
                current_num = int(current_num[:-1]) #Remove rightmost digit

        # Check 4 digits
        if len(str(current_num)) > 4:
            current_num = original_num

        # Check whether the resulting number is new
        if current_num not in unique_numbers:
            unique_numbers.add(current_num)
            numbers_to_explore.append(current_num)

        # print(f"Sequence: {sequence}, Button: {button}, Result: {current_num}")

    # Save the resulting number
    unique_numbers.add(int(current_num))
    # print(f"debug: unique numbers: {unique_numbers}")


total2 = sum(unique_numbers)
print(f"Part 2 Solution: {total2}")
