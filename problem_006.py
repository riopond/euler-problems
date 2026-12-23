# Problem 6:
#   The sum of the squares of the first ten natural numbers is, 
#   1^2 + 2^2 + ... + 10^2 = 385.
#   The square of the sum of the first ten natural numbers is, 
#   (1 + 2 + ... + 10)^2 = 55^2 = 3025.
#   Hence the difference between the sum of the squares of the first 
#   ten natural numbers and the square of the sum is  3025 - 385 = 2640.

#   Find the difference between the sum of the squares of the first 
#   one hundred natural numbers and the square of the sum. 


# Prompt the user to either keep default problem settings OR
# create their own limit
print("In Problem 6, we find the difference between the sum of the squares " \
"of the first 100 natural numbers and the square of the sum.")
print("Would you like to solve for the first 100 or input your own variable?")
change = input("Enter y (keep default) or n (change). ")

while True:
    if change == 'y':
        print("The range will remain the first 100.\n")
        problem_range = 100
        break
    elif change == 'n':
        try:
            problem_range = int(input("Please insert the new variable. "))
            print(f"The program will solve for the first {problem_range}\n")
            break
        except ValueError:
            print("Please input a proper integer value.")
    else:
        change = input("Please enter y or n. ")

square_of_sum = 0
sum_of_squares = 0

# Loop through the desired range
for current in range(1, problem_range+1):
    square_of_sum += current
    sum_of_squares += pow(current, 2)

# Ensure the square of sum is only done after all values are added
square_of_sum = pow(square_of_sum, 2)

# Ensure the result is not a negative number
if sum_of_squares > square_of_sum:
    result = sum_of_squares - square_of_sum
else:
    result = square_of_sum - sum_of_squares

# Output the result to the user
print("The difference of the sum of squares and the square of the sum is: ")
print(result)