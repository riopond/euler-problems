# Problem 15:
#   Starting in the top left corner of a 2x2 grid, and only being able 
#   to move right and down, there are exactly 6 routes to the bottom 
#   right corner.

#   How many such routes are there through a 20x20 grid?


# The size of the grid
# The number of vertices will be 1 more than the size of x and y
x = 20
y = 20

# Store the number of possible paths to get to each vertice
# All vertices at y = 0 has one path to it; no path  from above
possibilities = []
possibilities.insert(1, ([1] * (x+1)))

# We are using a Dynamic Programming method.
# Formula: 
# table[row][col] = table[row-1][col] + table[row][col-1]
for row in range(1, y+1):
    # Temporary list to hold the current row
    row_curr = []
    # Run through every total grid vertice
    for col in range(0, x+1):
        # Each edge vertice only has one path
        if col == 0:
            row_curr.insert(0, 1)
        else:
            value = possibilities[row-1][col] + row_curr[col-1]
            row_curr.insert(col, value)

    possibilities.insert(row, row_curr)

# Output the result to the user.
print(f"In a {x}x{x} grid, the number of unique paths is:")
print(possibilities[x][y])