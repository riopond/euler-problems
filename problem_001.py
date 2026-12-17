# Problem 1:
#   If we list all the numbers below 10 that are multiples of 3 or 5, 
#   we get 3, 5, 6, and 9. The sum of these multiples is 23.
# 
#   Find the sum of all the multiples of 3 or 5 below 1000.


# Prompt the user to either keep default problem settings OR
# create their own limit
print("In Problem 1, we find all multiples of 3 or 5 below 1000.")
print("Would you like to solve for 1000 or input your own variable?")
change = input("Enter y (keep default) or n (change). ")

while True:
    if change == 'y':
        print("The limit will remain 1000.\n")
        limit = 1_000
        break
    elif change == 'n':
        try:
            limit = int(input("Please insert the new variable. "))
            print(f"The program will solve for all multiples below {limit}\n")
            break
        except ValueError:
            print("Please input a proper integer value.")
    else:
        change = input("Please enter y or n. ")

# Lists of multiples relevant to this problem
threes = list(range(3, limit, 3))
fives = list(range(5, limit, 5))

# Loop through the lists and remove duplicate multiples
# from the fives list
for n in threes:
    for m in fives:
        if n == m:
            fives.remove(m)

# Using the sum() method, add all elements from the two lists
multiplesSum = sum(threes) + sum(fives)

# Output the result to the user
print(f"The sum of all multiples of 3 and/or 5 under {limit} are: ")
print(multiplesSum)