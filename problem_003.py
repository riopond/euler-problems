# Problem 3:
#   The prime factors of 13195 are 5, 7, 13, and 29.

#   What is the largest prime factor of the number 600851475143?
from analyser import primeFinder


# Prompt the user to either keep default problem settings OR
# create their own limit
print("In Problem 3, we find the largest prime factor of the given number" \
" 600851475143.")
print("Would you like to solve for the default or input your own variable?")
change = input("Enter y (keep default) or n (change). ")

while True:
    if change == 'y':
        print("The variable will remain 600851475143.\n")
        limit = 600_851_475_143
        break
    elif change == 'n':
        try:
            limit = int(input("Please insert the new variable. "))
            print(f"The program will find the largest P.F. of {limit}\n")
            break
        except ValueError:
            print("Please input a proper integer value.")
    else:
        change = input("Please enter y or n. ")

half = int(limit / 2) + 1

# Initialise a number to store the greatest prime factor
greatestPrime = None

# Start a loop to check all possible factors, start from the greatest
# Range avoids the factors 1 and the number itself
for i in range(2, half):
    if (limit % i) == 0:
        greaterFactor = int(limit / i)
        if(primeFinder(greaterFactor)):
            greatestPrime = greaterFactor
            break

# Check to make sure the loop found a solution
# Output the result to the user
if greatestPrime != None:
    print(f"The greatest prime factor of the given number {limit} is: ")
    print(greatestPrime)
else:
    print(f"The given number {limit} is prime.")