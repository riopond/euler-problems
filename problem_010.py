# Problem 10:
#   The sum of the primes below 10 is 2 + 3 + 5 + 7 = 17.

#   Find the sum of all the primes below two million.


from analyser import sieve_of_eratosthenes


# Create a variable that can be edited to the user's needs
limit = 2_000_000

prime_list = sieve_of_eratosthenes(limit)

# Print the output to the user.
print(f"The sum of all primes under {limit} is:")
print(sum(prime_list))