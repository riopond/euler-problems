# Problem 35:
#   The number, 197, is called a circular prime because all rotations of
#   the digits: 197, 971, 719, are themselves prime.

#   There are thirteen such primes below 100: 
#   2, 3, 5, 7, 11, 13, 17, 31, 37, 71, 73, 79, and 97.

#   How many circular primes are there below one million?


from analyser import primeFinder
from analyser import sieve_of_eratosthenes

# Stores the number of circular primes found.
circular = 0

# Create a variable that can be edited to the user's needs
limit = 1_000_000

prime_list = sieve_of_eratosthenes(limit)

# Loop through every known prime under the desired limit.
for prime in prime_list:
    # If the prime is not circular, Boolean will be marked False
    is_prime = True
    current_prime = str(prime)
    num_digits = len(current_prime)
    if num_digits > 1:
        for i in range(num_digits):
            current_prime = current_prime[1:num_digits] + current_prime[0]
            if not primeFinder(int(current_prime)):
                is_prime = False
                continue

    if is_prime:
        circular += 1

# Output result to the user
print(f"There are {circular} circular primes under {limit}.")