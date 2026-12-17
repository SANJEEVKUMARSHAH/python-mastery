
# ============================================================
# PYTHON STRINGS
# ============================================================
# A string is a sequence of characters enclosed within
# single quotes (' '), double quotes (" "), or triple quotes.
#
# Example:
# name = "Sanjeev"
# language = 'Python'
#
# Strings are immutable in Python.
# ============================================================


# ============================================================
# 1. STRING FUNCTIONS
# ============================================================

# 1.1 LENGTH OF STRING => len()
# len() returns the total number of characters in a string.
# Spaces are also counted.

# word = "sanjeev"
# print(len(word))       # Output: 7


# 1.2 STRING CONCATENATION
# Concatenation means joining two or more strings.
# The + operator is used to combine strings.

# first_name = "sanjeev"
# last_name = "shah"

# print("Welcome " + first_name + " " + last_name)
# Output: Welcome sanjeev shah


# 1.3 STRING INDEXING
# Indexing is used to access individual characters
# from a string using their position.
#
# Forward indexing starts from 0.
# Backward indexing starts from -1.

# word = "hanuman"

# print(word[0])         # Output: h
# print(word[3])         # Output: u
# print(word[-1])        # Output: n


# 1.4 ITERATING THROUGH A STRING
# A for loop can be used to access each character
# of a string one by one.

# word = "python"

# for ch in word:
#     print(ch)

# Output:
# p
# y
# t
# h
# o
# n


# ============================================================
# 2. STRING IMMUTABILITY
# ============================================================

# Strings are immutable, which means their individual
# characters cannot be modified after creation.

# word = "ram"
# word[0] = 'k'
# print(word)

# Output:
# TypeError: 'str' object does not support item assignment

# To modify a string, we can create a new string.

# word = "ram"
# word = "k" + word[1:]
# print(word)             # Output: kam


# ============================================================
# 3. STRING OPERATIONS
# ============================================================


# 3.1 STRING SLICING
# Slicing is used to extract a portion of a string.
#
# Syntax:
# string[start_index : end_index : step]
#
# start_index => Starting position (included).
# end_index   => Ending position (excluded).
# step        => Number of positions to skip.
#
# By default:
# start_index = 0
# end_index   = len(string)
# step        = 1

# word = "python"

# print(word[2:5])       # Output: tho
# print(word[0:3])       # Output: pyt
# print(word[:4])        # Output: pyth
# print(word[2:])        # Output: thon
# print(word[:])         # Output: python


# FORWARD AND BACKWARD INDEXING
#
# String:       p    y    t    h    o    n
# Forward:      0    1    2    3    4    5
# Backward:    -6   -5   -4   -3   -2   -1

# word = "python"

# print(word[0])         # Output: p
# print(word[-1])        # Output: n
# print(word[-4:-1])     # Output: tho

# STEP IN SLICING
# A negative step can reverse a string.

# print(word[::2])       # Output: pto
# print(word[::-1])      # Output: nohtyp


# ============================================================
# 4. STRING FORMATTING
# ============================================================

# String formatting allows us to insert variables and
# expressions into a string.
#
# There are two commonly used methods:
# 1. format() method
# 2. f-strings (modern and recommended)


# ------------------------------------------------------------
# 4.1 format() METHOD
# ------------------------------------------------------------

# The format() method replaces {} placeholders with values.

# a = 5
# b = 10
# total = a + b

# print("Sum is {}".format(total))
# Output: Sum is 15

# print("Language is {}".format("Python"))
# Output: Language is Python

# print("Sum of {} & {} is {}".format(a, b, total))
# Output: Sum of 5 & 10 is 15


# INDEX-BASED FORMATTING
# Values can be accessed using their index/position.
# Indexing starts from 0.

# print("Sum of {1} & {0} is {2}".format(a, b, total))
# Output: Sum of 10 & 5 is 15


# KEYWORD-BASED FORMATTING
# Values can be accessed using their assigned names.

# print("Values of a = {a} & b = {b}".format(a=5, b=10))
# Output: Values of a = 5 & b = 10


# ------------------------------------------------------------
# 4.2 F-STRINGS (FORMATTED STRING LITERALS)
# ------------------------------------------------------------

# f-strings are a modern and convenient way to format strings.
# Variables and expressions can be directly written inside {}.
#
# Syntax:
# f"Text {variable} {expression}"
#
# Advantage:
# - Easy to read and write.
# - Supports variables and expressions.
# - Less code compared to format().

a = 5
b = 10

print(f"Sum of {a} & {b} is {a+b}")
# Output: Sum of 5 & 10 is 15

print(f"Average of {a} & {b} is {(a+b)/2}")
# Output: Average of 5 & 10 is 7.5


# ============================================================
# 5. IMPORTANT NOTES
# ============================================================

# 1. A string is a sequence of characters.
# 2. Strings can use single, double, or triple quotes.
# 3. Strings are immutable.
# 4. len() returns the total number of characters.
# 5. + is used for string concatenation.
# 6. Indexing is used to access individual characters.
# 7. Slicing is used to extract a portion of a string.
# 8. The ending index in slicing is excluded.
# 9. Negative indexing starts from -1.
# 10. format() and f-strings are used for string formatting.
# 11. f-strings are generally preferred for readability.
# 12. Spaces are also counted as characters.


# ============================================================
# END OF PYTHON STRINGS
# ============================================================
