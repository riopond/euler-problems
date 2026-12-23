# Problem 10:
#   The sum of the primes below 10 is 2 + 3 + 5 + 7 = 17.

#   Find the sum of all the primes below two million.


from analyser import sieve_of_eratosthenes

# Prompt the user to either keep default problem settings OR
# create their own limit
print("In Problem 10, we find the sum of all primes below two million.")
print("Would you like to solve for 2,000,000 or input your own variable?")
change = input("Enter y (keep default) or n (change). ")

while True:
    if change == 'y':
        print("The limit will remain 2,000,000.\n")
        limit = 2_000_000
        break
    elif change == 'n':
        try:
            limit = int(input("Please insert the new variable. "))
            print(f"The program will solve for all primes below {limit}\n")
            break
        except ValueError:
            print("Please input a proper integer value.")
    else:
        change = input("Please enter y or n. ")

prime_list = sieve_of_eratosthenes(limit)

# Print the output to the user.
print(f"The sum of all primes under {limit} is:")
print(sum(prime_list))