# Problem 31:
#   In the United Kingdom the currency is made up of 
#   pound (£) and pence (p). 

#   There are eight coins in general circulation:
#       1p, 2p, 5p, 10p, 20p, 50p, £1 (100p), and £2 (200p).

#   It is possible to make £2 in the following way:
#       1×£1 + 1×50p + 2×20p + 1×5p + 1×2p + 3×1p

#   How many different ways can £2 be made using any number of coins?


# Stores all the possible pence and pound values
#currency = [1, 2, 5, 10, 20, 50, 100, 200]
currency = [1, 2, 5]

# Stores a constant value of the desired currency, can be adjusted
#goal = 200
goal = 5 ## TEMP TEMP TEMP

# Store the amount of possibilities per coin value
possibilities = []
possibilities.insert(0, ([0] * (goal+1)))
possibilities[0][0] = 1

# We are using a Dynamic Programming method.
# Formula: 
# table[row][col] = table[row-1][col] + table[row][col-currency[row-1]]
for row in range(0, len(currency)):
    if currency[row] == 1:
        possibilities.insert(row+1, ([1] * (goal+1)))
        continue
    row_curr = []
    for col in range(0, goal+1):
        if col == 0:
            row_curr.insert(0, 1)
        elif col < currency[row]:
            row_curr.insert(col, possibilities[row][col])
        else:
            print(f"goal coins: {col}")
            value = possibilities[row][col] + row_curr[col-currency[row-1]]
            print(value)
            row_curr.insert(col, value)

    possibilities.insert(row+1, row_curr)

print(possibilities)