# Problem 31:
#   In the United Kingdom the currency is made up of 
#   pound (£) and pence (p). 

#   There are eight coins in general circulation:
#       1p, 2p, 5p, 10p, 20p, 50p, £1 (100p), and £2 (200p).

#   It is possible to make £2 in the following way:
#       1×£1 + 1×50p + 2×20p + 1×5p + 1×2p + 3×1p

#   How many different ways can £2 be made using any number of coins?


# Stores all the possible pence and pound values
currency = [1, 2, 5, 10, 20, 50, 100, 200]

# Stores a constant value of the desired currency, can be adjusted
goal = 200

# Store the amount of combinations per each coin value
# Start with the known value of 0 coins
possibilities = []
possibilities.insert(0, ([0] * (goal+1)))
possibilities[0][0] = 1

# We are using a Dynamic Programming method.
# Formula: 
# table[row][col] = table[row-1][col] + table[row][col-currency[row-1]]
for row in range(0, len(currency)):
    # Check for the 1 pence coin value
    if currency[row] == 1:
        possibilities.insert(row+1, ([1] * (goal+1)))
        continue
    # Temporary list to hold the current row
    row_curr = []
    # Run through every total coin value up to the desired amount
    for col in range(0, goal+1):
        # When there is no necessary value, there is only 1 outcome
        if col == 0:
            row_curr.insert(0, 1)
        elif col < currency[row]:
            row_curr.insert(col, possibilities[row][col])
        else:
            value = possibilities[row][col] + row_curr[col-currency[row]]
            row_curr.insert(col, value)

    possibilities.insert(row+1, row_curr)

# Output the result to the user
print(f"The total number of unique combinations for {goal} pence is: ")
print(f"{possibilities[len(possibilities)-1][200]}")