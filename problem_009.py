# Problem 9:
#   A Pythagorean triplet is a set of three natural numbers, a < b < c,
#   for which:
#   a^2 + b^2 = c^2

#   For example, 
#   3^2 + 4^2 = 9 + 16 = 25 = 5^2

#   There exists exactly one Pythagorean triplet for which 
#   a + b + c = 1000.
#   Find the product abc.


import math


# Prompt the user to either keep default problem settings OR
# create their own limit
print("In Problem 9, we solve for the Pythagorean triplet for which: \n" \
"a + b + c = 1000.")
print("Would you like to solve for 1000 or input your own variable?")
change = input("Enter y (keep default) or n (change). ")

while True:
    if change == 'y':
        print("The limit will remain 1000.\n")
        goal_sum = 1_000
        break
    elif change == 'n':
        try:
            goal_sum = int(input("Please insert the new variable. "))
            print(f"The program will solve for the sum of {goal_sum}\n")
            break
        except ValueError:
            print("Please input a proper integer value.")
    else:
        change = input("Please enter y or n. ")

# Loop through every possible combination of Pythagorean triplets
for a in range(1, goal_sum):
    # Ensure b is always greater than a
    for b in range(a+1, goal_sum):
        c = math.sqrt(pow(a, 2) + pow(b,2))

        if (a+b+c) == goal_sum:
            # Result found, print to the user
            print(f"The three values are: {a} {b} {int(c)}")
            print(f"The product is: {int(a*b*c)}")
        elif (a+b+c) > goal_sum:
            break