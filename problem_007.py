# Problem 7:
#   By listing the first six prime numbers: 2, 3, 5, 7, 11, and 13, 
#   we can see that the 6th prime is 13.

#   What is the 10,001st prime number?


from analyser import primeFinder


# Prompt the user to either keep default problem settings OR
# create their own limit
print("In Problem 7, we are searching for the 10,001st prime number.")
print("Would you like to solve for the default or input your own variable?")
change = input("Enter y (keep default) or n (change). ")

while True:
    if change == 'y':
        print("The program will search for the 10,001st prime.\n")
        requested_prime = 10_001
        break
    elif change == 'n':
        try:
            requested_prime = int(input("Please insert the new variable. "))
            print(f"The program will solve for prime # {requested_prime}\n")
            break
        except ValueError:
            print("Please input a proper integer value.")
    else:
        change = input("Please enter y or n. ")

# List that will store all found prime values up to requested
prime_numbers = []

# Start the prime number search from 2
current = 2

while len(prime_numbers) != requested_prime:
    if primeFinder(current):
        prime_numbers.append(current)

    current += 1

# Output the result to the user
print(f"The {requested_prime} position prime value is: ")
print(prime_numbers[-1])