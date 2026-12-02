# Holds the robot's program
rob_program: str = ""

# Open the input file
with open("input.txt") as f:
    
    #Read the program from the file
    line = f.readline()
    rob_program = line.strip()

# Save the robot's current position
cur_position: chr = 'r'

# Dictionary holding the different color positions ['color': index]
colors: dict[chr, int] = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

# Holds distance traveled
distance: int = 0

# Follow the program
for c in rob_program:

    # If the current color, just travel 6 places and stay on the same letter
    if c == cur_position:
        distance += 6
    else:
        # See how far it travels (if the next color's index is less than current color's index, 
        # we will add 6 to the next color's index first)
        if colors[c] < colors[cur_position]:
            distance += ((colors[c] + 6) - colors[cur_position])
        else:
           distance += (colors[c] - colors[cur_position])

        #Save the new position
        cur_position = c

#Display results
print(f"Total distance traveled: {distance}")