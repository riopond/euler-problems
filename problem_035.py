# Problem 35:
#   The number, 197, is called a circular prime because all rotations of
#   the digits: 197, 971, 719, are themselves prime.

#   There are thirteen such primes below 100: 
#   2, 3, 5, 7, 11, 13, 17, 31, 37, 71, 73, 79, and 97.

#   How many circular primes are there below one million?


import math
from analyser import primeFinder

def sieve_of_eratosthenes(limit):
    # Initialise a list that stores all numbers under limit as a Boolean
    num_list = [True for i in range(limit)]
    num_list[0] = False
    num_list[1] = False

    for current in range(2, math.floor(math.sqrt(limit)) + 1):
        if primeFinder(num_list[current]):
            for multiple in range(pow(current, 2), limit, current):
                num_list[multiple] = False

    return [prime for prime in range(limit) if num_list[prime] is True]

# Stores the number of circular primes found.
# We are already given 13 under 100.
circular = 13

# Create a variable that can be edited to the user's needs
limit = 1_000_000

prime_list = sieve_of_eratosthenes(limit)