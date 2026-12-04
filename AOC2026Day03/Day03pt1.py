#Holds the grid
grid: list[list[chr]] = []

# Holds the coordinates of trees (x,y)
tree_coords: set[tuple[int, int]] = set()

# Open the input file
with open("input.txt") as f:

    y: int = 0
    
    # Go through each row of trees
    for line in f.readlines():
        
        line = line.strip()

        row: list[chr] = []
        
        # Check each character for a tree (#) and also append the character to the grid
        x: int = 0
        for c in line:
            row.append(c)

            if c == '#':
                tree_coords.add((x, y))

            x += 1

        #Append the row to the grid
        grid.append(row)

        y += 1 #Moving down a row

#Boundaries of the grid
boundary_x: int = len(grid[0])
boundary_y: int = len(grid)

#Keep track of squares
num_squares: int = 0

#Go through each tree and use it as a top left corner to check for a square.
for tree in tree_coords:
    
    #Check for squares
    square_step: int = 1

    #Make sure we are within boundaries
    while tree[0] + square_step < boundary_x and tree[1] + square_step < boundary_y:

        #Check if the top right, bottom left, and bottom right are trees, then it's a valid square.
        if ((tree[0] + square_step, tree[1]) in tree_coords and 
            (tree[0], tree[1] + square_step) in tree_coords and 
            (tree[0] + square_step, tree[1] + square_step) in tree_coords):
            num_squares += 1

        square_step += 1

print(f"Total sqaures: {num_squares}")

