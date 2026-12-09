# Problem 35:
#   The number, 197, is called a circular prime because all rotations of
#   the digits: 197, 971, 719, are themselves prime.

#   There are thirteen such primes below 100: 
#   2, 3, 5, 7, 11, 13, 17, 31, 37, 71, 73, 79, and 97.

#   How many circular primes are there below one million?


#import math
from analyser import primeFinder
from analyser import sieve_of_eratosthenes



# Stores the number of circular primes found.
# We are already given 13 under 100.
circular = 13

# Create a variable that can be edited to the user's needs
limit = 1_000_000

prime_list = sieve_of_eratosthenes(limit)

for i in prime_list:
    num_digits = len(str(i))
    print(num_digits)
    