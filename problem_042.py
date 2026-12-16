# Problem 42:
#   The nth term of the sequence of triangle numbers is given by 
#   t_n = 1/2 n(n+1); so the first ten triangle numbers are:
#       1, 3, 6, 10, 15, 21, 28, 36, 45, 55, ...

#   By converting each letter in a word to a number corresponding to 
#   its alphabetical position and adding these values we form a word 
#   value. For example, the word value for SKY is
#           19 + 11 + 25 = 55 = t_10. 
#
#   If the word value is a triangle number then we shall call the word 
#   a triangle word.

#   Using words.txt, a 16K text file containing nearly two-thousand 
#   common English words, how many are triangle words?


# Read in data from the data file. Custom data can be used in the file.
file = open('data/0042_words.txt')
data = file.read().split(',') # The data must be manually split
data = [word[1:-1] for word in data] # Quotation marks removed
data.sort()

# Dictionary defining every letter and their value
letters = {'A': 1, 'B': 2, 'C': 3, 'D': 4, 'E': 5, 'F': 6, 'G': 7, 
            'H': 8, 'I': 9, 'J': 10, 'K': 11, 'L': 12, 'M': 13, 'N': 14,
            'O': 15, 'P': 16, 'Q': 17, 'R': 18, 'S': 19, 'T': 20, 
            'U': 21, 'V': 22, 'W': 23, 'X': 24, 'Y': 25, 'Z': 26}

# Store the numerical value of each word
# Also helps calculate the maximum value to know what range of triangle
# numbers to check for
data_int = []

for word in range(0, len(data)):
    word_len = 0
    for char in data[word]:
        word_len += letters.get(char)

    data_int.insert(word, word_len)

# Store the greatest word value from the dataset
greatest = max(data_int)

# Calculate all relevant triangle numbers and store them in the list
# Prevents repetitive calculation
triangle_nums = []

n = 1

while True:
    t_n = int((1/2)*(n*(n+1)))

    # Loop will end here if conditions are met
    # At end of loop, all necessary triangle numbers are found
    if t_n > greatest:
        break

    triangle_nums.insert((n-1), t_n)
    n += 1

# Integer to store the result of this problem
total = 0

for word in data_int:
    if word in triangle_nums:
        total += 1

#Output the result to the user
print(f"From the data provided, there are {total} triangle words.")