
"""
PYTHON BASICS: CONDITIONAL STATEMENTS, LOOPS AND FUNCTIONS

Topics Covered:
1. Conditional Statements (if, elif, else)
2. Nested Conditional Statements
3. Match-Case Statement
4. Loops (while and for)
5. Range() Function
6. Membership and Counting
7. Break and Continue
8. Functions
9. Lambda Functions
"""


# ============================================================
# 1. CONDITIONAL STATEMENTS
# ============================================================

"""
Definition:
Conditional statements are used to execute different blocks
of code depending on whether a given condition is True or False.

Types:
1. if statement
2. if-else statement
3. if-elif-else statement
"""


# 1.1 IF-ELSE STATEMENT

"""
Concept:
- if: Executes code when the condition is True.
- else: Executes code when the condition is False.

Note:
Use proper comparison operators (>, <, >=, <=, ==, !=).
"""

age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")


# 1.2 IF-ELIF-ELSE STATEMENT

"""
Concept:
Used when we have multiple conditions to check.

- if: Checks the first condition.
- elif: Checks another condition if previous conditions are False.
- else: Executes when none of the conditions are True.
"""

age = int(input("Enter your age: "))

if age < 18:
    print("You are a minor.")

elif age < 30:
    print("You are a young adult.")

elif age < 40:
    print("You are an adult.")

else:
    print("You are 40 or above.")


# 1.3 TRAFFIC LIGHT PROBLEM

"""
Example:
Demonstrates how conditional statements work with strings.
"""

color = input("Enter the traffic light color: ").lower()

if color == "red":
    print("STOP")

elif color == "green":
    print("GO")

elif color == "yellow":
    print("WAIT")

else:
    print("Invalid color!")


# ============================================================
# 2. NESTED CONDITIONAL STATEMENTS
# ============================================================

"""
Definition:
A conditional statement written inside another conditional
statement is called a nested conditional statement.

Concept:
The inner condition is checked only when the outer condition
allows the program to enter that block.
"""

username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin":

    if password == "pass":
        print("Welcome", username)

    else:
        print("Incorrect password.")

else:
    print("Incorrect username.")


# ============================================================
# 3. MATCH-CASE STATEMENT
# ============================================================

"""
Definition:
The match-case statement is used for pattern matching.
It provides an alternative to multiple if-elif statements.

Important:
- match: Checks the given value.
- case: Defines a matching pattern.
- case _: Default case (similar to else).

Note:
match-case was introduced in Python 3.10.
"""

color = input("Enter traffic light color: ").lower()

match color:
    case "green":
        print("GO")

    case "yellow":
        print("WAIT")

    case "red":
        print("STOP")

    case _:
        print("Invalid color!")


# ============================================================
# 4. LOOPS
# ============================================================

"""
Definition:
Loops are used to execute a block of code repeatedly.

Types of loops in Python:
1. while loop
2. for loop
"""


# 4.1 WHILE LOOP

"""
Definition:
A while loop repeatedly executes a block of code as long as
the given condition remains True.

Syntax:

while condition:
    # statements
"""

count = 1

while count <= 5:
    print(count)
    count += 1

# Output: 1 2 3 4 5


# Example: Print a message 5 times

count = 1

while count <= 5:
    print("Jay Shree Ram Bajrangbali")
    count += 1


# 4.2 FOR LOOP

"""
Definition:
A for loop is used to iterate over a sequence such as
a string, list, tuple, or range.

Syntax:

for variable in sequence:
    # statements
"""

# Print numbers from 0 to 4

for i in range(5):
    print(i)


# ============================================================
# 5. RANGE() FUNCTION
# ============================================================

"""
Definition:
The range() function generates a sequence of numbers.

Syntax:
range(start, stop, step)

Parameters:
- start: Starting value (default = 0).
- stop: Ending value (exclusive / not included).
- step: Difference between consecutive numbers (default = 1).

Note:
The stop parameter is compulsory.
"""

# Example 1: range(stop)

for i in range(5):
    print(i)

# Output: 0, 1, 2, 3, 4


# Example 2: range(start, stop)

for i in range(2, 6):
    print(i)

# Output: 2, 3, 4, 5


# Example 3: range(start, stop, step)

for i in range(2, 10, 2):
    print(i)

# Output: 2, 4, 6, 8


# ============================================================
# 6. COUNTING CHARACTERS USING LOOPS
# ============================================================

"""
Concept:
We can use a for loop to iterate through each character
of a string and count characters based on a condition.
"""


# 6.1 COUNT THE NUMBER OF 'i' IN A STRING

word = "artificial intelligence"
count = 0

for ch in word:
    if ch == "i":
        count += 1

print("Total number of i:", count)


# 6.2 COUNT VOWELS IN A WORD

"""
Concept:
Vowels are: a, e, i, o, u.

The 'in' membership operator checks whether a character
exists inside a given sequence.
"""

word = input("Enter a word: ")
vowels = "aeiou"
count = 0

for ch in word.lower():
    if ch in vowels:
        count += 1

print("Total number of vowels:", count)


# ============================================================
# 7. BREAK AND CONTINUE STATEMENTS
# ============================================================

"""
BREAK:
Terminates the loop immediately and transfers control
outside the loop.

CONTINUE:
Skips the current iteration and moves to the next iteration.
"""


# 7.1 BREAK STATEMENT

for i in range(8):

    if i == 5:
        break

    print(i)

# Output: 0, 1, 2, 3, 4


# 7.2 CONTINUE STATEMENT

for i in range(8):

    if i == 5:
        continue

    print(i)

# Output: 0, 1, 2, 3, 4, 6, 7


# ============================================================
# 8. FUNCTIONS
# ============================================================

"""
Definition:
A function is a reusable block of code designed to perform
a specific task.

Advantages:
1. Code reusability.
2. Reduces code repetition.
3. Makes programs easier to understand.
4. Improves code organization.

Syntax:

def function_name(parameters):
    # statements
    return value

function_name(arguments)  # Function call
"""


# 8.1 SIMPLE FUNCTION

def say_hello():
    print("Hello Sanjeev!")

# Function call
say_hello()


# 8.2 FUNCTION CALLING ANOTHER FUNCTION

def say_hello():
    print("Hello!")

def greet():
    say_hello()
    print("Namaste!")

greet()


# 8.3 FUNCTION WITH PARAMETERS AND RETURN VALUE

"""
Parameters:
Variables defined inside the function definition.

Arguments:
Actual values passed during the function call.

Return:
The return statement sends a result back to the caller.
"""

def add(a, b):
    return a + b

result = add(2, 4)

print("Sum is:", result)


# IMPORTANT: INPUT() RETURNS A STRING

"""
input() always returns a string.

If we perform addition directly on two input strings,
Python concatenates them instead of doing numerical addition.

Example:
"5" + "6" = "56"

Solution:
Convert input values into integers using int().
"""

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

result = add(a, b)

print("Sum is:", result)


# 8.4 FUNCTION INSIDE ANOTHER FUNCTION

def calculate_sum(a, b):
    return a + b

def calculate_average(a, b):
    total = calculate_sum(a, b)
    return total / 2

print("Sum:", calculate_sum(3, 5))
print("Average:", calculate_average(3, 5))


# ============================================================
# 9. LAMBDA FUNCTION
# ============================================================

"""
Definition:
A lambda function is a small anonymous function defined
using the lambda keyword.

Syntax:
lambda arguments: expression

Features:
1. Does not require a function name.
2. Can accept multiple arguments.
3. Contains only one expression.
4. Automatically returns the result of that expression.

Use:
Useful for short and simple operations.
"""

# Normal function

def add_numbers(a, b, c):
    return a + b + c

print("Normal function:", add_numbers(3, 5, 7))


# Equivalent lambda function

add_numbers = lambda a, b, c: a + b + c

print("Lambda function:", add_numbers(3, 5, 7))


# ============================================================
# END OF NOTES
# ============================================================
