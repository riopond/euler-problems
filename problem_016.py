# Problem 16:
#   2^15 = 32768 and the sum of its digits is:
#   3 + 2 + 7 + 6 + 8 = 26.

#   What is the sum of the digits of the number 2^1000 ?


# Prompt the user to either keep default problem settings OR
# create their own limit
print("In Problem 16, we solve for the sum of the digits of the number " \
"2^1000.")
print("Would you like to use the exponent 1000 (default) or use a new value?")
change = input("Enter y (keep default) or n (change). ")

while True:
    if change == 'y':
        print("The exponent will remain 1000.\n")
        exponent = 1_000
        break
    elif change == 'n':
        try:
            exponent = int(input("Please insert the new variable. "))
            print(f"The program will solve for 2^{exponent}.\n")
            break
        except ValueError:
            print("Please input a proper integer value.")
    else:
        change = input("Please enter y or n. ")


# Variables to hold calculated integers
power = pow(2, exponent)
sum = 0

# Run through every digit in the resulting power
for i in str(power):
    sum += int(i)

# Print the result to the user
print(f"The sum of the digits in 2^{exponent} is:")
print(sum)