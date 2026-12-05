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

#Go through each tree and use it as a top to check for a square.
for tree in tree_coords:
    
    #Check for squares
    for y in range(tree[1] + 1, boundary_y):

        #Make sure we are checking from 0 -> 90 degrees
        for x in range(0, tree[0] + 1):

            #Vectors for squares
            vec_1: tuple[int, int] = tuple()
            vec_2: tuple[int, int] = tuple()
            
            #If a tree is found, then caluclate possible vectors to check for other trees and check
            if (x,y) in tree_coords:
                vec_1 = (x - tree[0], y - tree[1])
                vec_2 = (vec_1[1], -vec_1[0]) #Flip vec_1 to get the other side

                #See if there is a square (we already know adding vec_1 gives us a tree so skip that)
                if ( (tree[0] + vec_2[0], tree[1] + vec_2[1]) in tree_coords and
                        (tree[0] + vec_1[0] + vec_2[0], tree[1] + vec_1[1] + vec_2[1]) in tree_coords):
                    num_squares += 1


print(f"Total sqaures: {num_squares}")

