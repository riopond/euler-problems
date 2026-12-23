# Problem 5:
#   2520 is the smallest number that can be divided by each of the 
#   numbers from 1 to 10 without any remainder.

#   What is the smallest positive number that is evenly divisible 
#   by all of the numbers from 1 to 20?


from analyser import primeFinder

# The dictionary will store the greatest power of each prime number
prime_factorisation = {}
multiple = 1

# Prompt the user to either keep default problem settings OR
# create their own limit
print("In Problem 5, we find the smallest positive number that is evenly " \
"divisible by all the numbers from 1 to 20.")
print("Would you like to solve for 1-20 or input your own maximum variable?")
change = input("Enter y (keep default) or n (change). ")

while True:
    if change == 'y':
        print("The limit will remain 20.\n")
        limit = 20
        break
    elif change == 'n':
        try:
            limit = int(input("Please insert the new variable. "))
            print(f"The program will solve for the smallest positive number " \
            "below {limit}\n")
            break
        except ValueError:
            print("Please input a proper integer value.")
    else:
        change = input("Please enter y or n. ")

for i in range(2, limit + 1):
    # The prime will first be stored as a dictionary key
    if primeFinder(i) == True:
        prime_factorisation[i] = 1
    # No prime greater than 3 will exceed power of 1 for range 1-20
    elif i % 3 == 0:
        power = 1
        quotient = i / 3
        # Keep looping until the final root is found
        while quotient % 3 == 0:
            power += 1
            quotient = quotient / 3
        if prime_factorisation[3] < power:
            prime_factorisation[3] = power
    elif i % 2 == 0:
        power = 1
        quotient = i / 2
        while quotient % 2 == 0:
            power += 1
            quotient = quotient / 2
        if prime_factorisation[2] < power:
            prime_factorisation[2] = power

# In order to calculate the LCM, multiply all prime factorisations
# Output the current prime and power being multiplied
for k, v in prime_factorisation.items():
    print(f"Prime: {k} Highest Power: {v}")
    multiple *= pow(k, v)

# Output the final result to the user
print(f"The result is: {multiple}")