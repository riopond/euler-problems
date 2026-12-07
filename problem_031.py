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

# Stores the found number of possible combinations
possibilties = 0

# Store the amount of possibilities per coin value
row_prev = [1] * goal
row_curr = []

# We are using a Dynamic Programming method.
# Formula: 
# table[row][col] = table[row-1][col] + table[row][col-currency[row-1]]

# Start from the second coin value;
# There is only 1 way to make anything in 1 pence.
for row in range(1, len(currency)):
    for col in range(0, goal):
        if col == 0:
            row_curr.insert(0, 1)
        row_curr.insert(col, 
                        (row_prev[col] +
                         row_curr[(col-currency[row-1])]))

    row_prev = row_curr

    print(f"result for coin {currency[row]} is {row_curr[199]}")