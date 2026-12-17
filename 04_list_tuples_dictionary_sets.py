
# ============================================================
# PYTHON COLLECTIONS
# ============================================================
# Python provides four main built-in collection data types:
#
# 1. List       => Mutable, Ordered, Allows Duplicates
# 2. Tuple      => Immutable, Ordered, Allows Duplicates
# 3. Dictionary => Mutable, Insertion Ordered, Key-Value Pairs
# 4. Set        => Mutable, Unordered, Unique Elements
#
# Collections are used to store multiple values in a
# single variable.
# ============================================================


# ============================================================
# 1. LISTS
# ============================================================

# A list is an ordered and mutable collection of elements.
#
# Features:
# - Lists are mutable (elements can be changed).
# - Lists are ordered (maintain insertion order).
# - Lists allow duplicate values.
# - Lists can store different data types.
# - Lists are created using square brackets [].
#
# Syntax:
# list_name = [value1, value2, value3]


# ------------------------------------------------------------
# 1.1 CREATING A LIST
# ------------------------------------------------------------

# name = [99, 88, 75, 64]
# print(name)
# Output: [99, 88, 75, 64]

# A list can contain different data types.

# data = ["Sanjeev", 27, 3.75, True]
# print(data)


# ------------------------------------------------------------
# 1.2 LIST INDEXING
# ------------------------------------------------------------

# Indexing is used to access individual elements.
#
# Forward indexing starts from 0.
# Backward indexing starts from -1.

# name = [99, 88, 75, 64]

# print(name[0])       # Output: 99
# print(name[2])       # Output: 75
# print(name[-1])      # Output: 64


# ------------------------------------------------------------
# 1.3 LIST SLICING
# ------------------------------------------------------------

# Slicing is used to extract a portion of a list.
#
# Syntax:
# list_name[start_index : end_index : step]
#
# start_index => Starting position (included).
# end_index   => Ending position (excluded).
# step        => Number of positions to skip.
#
# Default start = 0
# Default end   = len(list)
# Default step  = 1

# name = [99, 88, 75, 64]

# print(name[1:3])      # Output: [88, 75]
# print(name[-3:-1])    # Output: [88, 75]
# print(name[:2])       # Output: [99, 88]
# print(name[2:])       # Output: [75, 64]
# print(name[:])        # Output: [99, 88, 75, 64]


# ------------------------------------------------------------
# 1.4 LIST METHODS
# ------------------------------------------------------------

# List methods are built-in functions used to perform
# operations on lists.


# A. append()
# Adds a single element at the end of the list.

# name = [12, 13, 14, 15, 16]
# name.append(10)
# print(name)
# Output: [12, 13, 14, 15, 16, 10]


# B. insert()
# Inserts an element at a specified index.
#
# Syntax: list.insert(index, element)

# name = [12, 13, 14, 15, 16]
# name.insert(1, 20)
# print(name)
# Output: [12, 20, 13, 14, 15, 16]


# C. extend()
# Adds multiple elements from another iterable.

# name = [1, 2, 3]
# name.extend([4, 5, 6])
# print(name)
# Output: [1, 2, 3, 4, 5, 6]


# D. sort()
# Arranges list elements in ascending order by default.
#
# The list must contain mutually comparable elements.

# name = [16, 12, 15, 13, 14]
# name.sort()
# print(name)
# Output: [12, 13, 14, 15, 16]


# E. sort(reverse=True)
# Arranges elements in descending order.

# name = [12, 13, 14, 15, 16]
# name.sort(reverse=True)
# print(name)
# Output: [16, 15, 14, 13, 12]


# F. reverse()
# Reverses the current order of elements.
# It does not sort the list.

# name = [12, 13, 14, 15, 16]
# name.reverse()
# print(name)
# Output: [16, 15, 14, 13, 12]


# G. remove()
# Removes the first occurrence of a specified value.

# name = [10, 20, 30, 20]
# name.remove(20)
# print(name)
# Output: [10, 30, 20]


# H. pop()
# Removes and returns an element.
# By default, it removes the last element.
# An index can also be provided.

# name = [10, 20, 30, 40]
# name.pop()
# print(name)
# Output: [10, 20, 30]

# name.pop(0)
# print(name)
# Output: [20, 30]


# I. clear()
# Removes all elements from the list.

# name = [10, 20, 30]
# name.clear()
# print(name)
# Output: []


# J. index()
# Returns the index of the first occurrence of a value.

# name = [10, 20, 30, 20]
# print(name.index(20))
# Output: 1


# K. count()
# Returns the number of occurrences of a value.

# name = [10, 20, 30, 20, 20]
# print(name.count(20))
# Output: 3


# L. copy()
# Creates a shallow copy of a list.

# name = [10, 20, 30]
# new_name = name.copy()
# print(new_name)
# Output: [10, 20, 30]


# ------------------------------------------------------------
# 1.5 LOOPS WITH LISTS
# ------------------------------------------------------------

# A for loop is used to access each element one by one.

# num = [1, 4, 3, 2, 5, 7, 6, 9]

# for val in num:
#     print(val)


# ------------------------------------------------------------
# 1.6 FIND THE INDEX OF A VALUE
# ------------------------------------------------------------

# We can use a loop and a counter to find the index
# of a particular element in a list.

# num = [1, 4, 3, 2, 5, 7, 6, 9]

# x = 9
# idx = 0

# for val in num:
#     if val == x:
#         print("Index:", idx)
#     idx += 1

# Output: Index: 7

# Alternative using enumerate():

# for idx, val in enumerate(num):
#     if val == x:
#         print("Index:", idx)


# ------------------------------------------------------------
# 1.7 IMPORTANT LIST NOTES
# ------------------------------------------------------------

# 1. Lists are mutable.
# 2. Lists maintain insertion order.
# 3. Lists allow duplicate elements.
# 4. Lists support indexing and slicing.
# 5. Lists can contain different data types.
# 6. append() adds one element.
# 7. extend() adds multiple elements.
# 8. insert() adds an element at a specified index.
# 9. sort() arranges elements.
# 10. reverse() reverses the current order.
# 11. Most list modification methods change the original list
#     and return None.
# 12. Lists are commonly used in DSA for storing sequences.


# ============================================================
# 2. TUPLES
# ============================================================

# A tuple is an ordered and immutable collection of elements.
#
# Features:
# - Tuples are immutable (cannot be modified after creation).
# - Tuples maintain insertion order.
# - Tuples allow duplicate values.
# - Tuples can store different data types.
# - Tuples are generally created using parentheses ().
#
# Syntax:
# tuple_name = (value1, value2, value3)


# ------------------------------------------------------------
# 2.1 CREATING A TUPLE
# ------------------------------------------------------------

# tup = (1, 2, 3, 4, 5, 8, 6, 7, 0)

# print(tup)
# Output: (1, 2, 3, 4, 5, 8, 6, 7, 0)

# print(len(tup))
# Output: 9


# ------------------------------------------------------------
# 2.2 TUPLE INDEXING
# ------------------------------------------------------------

# Indexing is used to access individual tuple elements.

# tup = (1, 2, 3, 4, 5, 8, 6, 7, 0)

# print(tup[2])
# Output: 3

# print(tup[-1])
# Output: 0


# ------------------------------------------------------------
# 2.3 TUPLE IMMUTABILITY
# ------------------------------------------------------------

# Tuples are immutable.
# We cannot change, add, or remove individual elements
# after creating a tuple.

# tup = (1, 2, 3, 4, 5)

# tup[2] = 10
# TypeError: 'tuple' object does not support item assignment

# Note:
# print(tup[2] = 10) is also invalid syntax.
# Assignment cannot be performed inside print().


# ------------------------------------------------------------
# 2.4 SLICING IN TUPLES
# ------------------------------------------------------------

# Tuple slicing works similarly to list slicing.

# tup = (1, 2, 3, 4, 5, 6)

# print(tup[:3])
# Output: (1, 2, 3)

# print(tup[2:5])
# Output: (3, 4, 5)


# ------------------------------------------------------------
# 2.5 TUPLES WITH LOOPS
# ------------------------------------------------------------

# We can use a loop to access tuple elements
# and calculate their sum.

# tup = (1, 2, 3, 4, 5, 6)

# total = 0

# for val in tup:
#     total += val

# print(f"Sum is {total}")
# Output: Sum is 21


# ------------------------------------------------------------
# 2.6 TUPLE METHODS
# ------------------------------------------------------------

# Tuples have two commonly used built-in methods.


# A. index()
# Returns the index of the first occurrence of a value.

# t = (1, 2, 3, 4, 2, 2, 5)

# print(t.index(2))
# Output: 1


# B. count()
# Returns the total number of occurrences of a value.

# print(t.count(2))
# Output: 3


# ------------------------------------------------------------
# 2.7 SINGLE ELEMENT TUPLE
# ------------------------------------------------------------

# A single-element tuple must contain a comma.
# Without the comma, Python treats it as a normal value.

# tup = (10)
# print(type(tup))
# Output: <class 'int'>

# tup = (10,)
# print(type(tup))
# Output: <class 'tuple'>


# ------------------------------------------------------------
# 2.8 IMPORTANT TUPLE NOTES
# ------------------------------------------------------------

# 1. Tuples are immutable.
# 2. Tuples maintain insertion order.
# 3. Tuples allow duplicate values.
# 4. Tuples support indexing and slicing.
# 5. Tuples have two main methods: index() and count().
# 6. A single-element tuple requires a comma.
# 7. Tuples are useful for storing fixed collections of data.
# 8. Tuples can be used as dictionary keys if all their
#    elements are hashable.


# ============================================================
# 3. DICTIONARIES
# ============================================================

# A dictionary is a mutable collection that stores data
# in key-value pairs.
#
# Features:
# - Dictionaries are mutable.
# - Dictionaries maintain insertion order (Python 3.7+).
# - Keys must be unique.
# - Keys must be hashable.
# - Values can be of any data type.
# - Dictionaries are created using curly braces {}.
#
# Syntax:
# dictionary = {
#     "key1": "value1",
#     "key2": "value2"
# }


# ------------------------------------------------------------
# 3.1 CREATING A DICTIONARY
# ------------------------------------------------------------

# info = {
#     "name": "sanjeev",
#     "roll": 27,
#     "subjects": ["math", "nepali"]
# }

# print(info)

# Output:
# {'name': 'sanjeev', 'roll': 27, 'subjects': ['math', 'nepali']}


# ------------------------------------------------------------
# 3.2 ACCESSING DICTIONARY VALUES
# ------------------------------------------------------------

# Values are accessed using their corresponding keys.

# print(info["name"])
# Output: sanjeev

# print(info["roll"])
# Output: 27

# print(type(info))
# Output: <class 'dict'>


# ------------------------------------------------------------
# 3.3 ADDING AND UPDATING ELEMENTS
# ------------------------------------------------------------

# We can add a new key-value pair or update an existing one.

# info["city"] = "Kathmandu"  # Adds a new key
# info["roll"] = 30           # Updates an existing value

# print(info)


# ------------------------------------------------------------
# 3.4 DICTIONARY METHODS
# ------------------------------------------------------------

# A. keys()
# Returns a view containing all dictionary keys.

# print(info.keys())
# Output: dict_keys(['name', 'roll', 'subjects'])


# B. values()
# Returns a view containing all dictionary values.

# print(info.values())
# Output:
# dict_values(['sanjeev', 27, ['math', 'nepali']])


# C. items()
# Returns a view of key-value pairs as tuples.

# print(info.items())
# Output:
# dict_items([
#   ('name', 'sanjeev'),
#   ('roll', 27),
#   ('subjects', ['math', 'nepali'])
# ])


# D. get()
# Returns the value associated with a key.
# If the key does not exist, it returns None by default.
# We can also provide a default value.

# print(info.get("name"))
# Output: sanjeev

# print(info.get("age"))
# Output: None

# print(info.get("age", 0))
# Output: 0


# E. update()
# Adds new key-value pairs or updates existing ones.

# info.update({
#     "city": "Kathmandu"
# })

# print(info)


# F. pop()
# Removes a specified key and returns its value.

# info.pop("roll")
# print(info)


# G. popitem()
# Removes and returns the last inserted key-value pair.

# info.popitem()
# print(info)


# H. setdefault()
# Returns the value of a key.
# If the key does not exist, inserts it with a default value.

# info.setdefault("age", 20)
# print(info)


# I. copy()
# Creates a shallow copy of a dictionary.

# new_info = info.copy()
# print(new_info)


# J. clear()
# Removes all key-value pairs.

# info.clear()
# print(info)
# Output: {}


# ------------------------------------------------------------
# 3.5 DICTIONARY ERROR HANDLING
# ------------------------------------------------------------

# Accessing a missing key using [] raises a KeyError.

# info = {"name": "sanjeev"}

# print(info["ram"])
# Output: KeyError: 'ram'

# To avoid this error, use get().

# print(info.get("ram"))
# Output: None


# ------------------------------------------------------------
# 3.6 LOOPS WITH DICTIONARIES
# ------------------------------------------------------------

# A. Loop through keys.

# for key in info:
#     print(key)


# B. Loop through values.

# for value in info.values():
#     print(value)


# C. Loop through keys and values together.

# for key, value in info.items():
#     print(key, ":", value)


# ------------------------------------------------------------
# 3.7 IMPORTANT DICTIONARY NOTES
# ------------------------------------------------------------

# 1. Dictionaries store data in key-value pairs.
# 2. Dictionaries are mutable.
# 3. Dictionaries maintain insertion order.
# 4. Dictionary keys must be unique.
# 5. Keys must be hashable (e.g. strings, numbers, tuples
#    containing only hashable elements).
# 6. Values can contain any data type.
# 7. get() avoids KeyError for missing keys.
# 8. update() adds or updates key-value pairs.
# 9. keys(), values(), and items() return dictionary views.
# 10. Dictionaries are commonly used for structured data,
#     configuration, and fast key-based lookups.


# ============================================================
# 4. SETS
# ============================================================

# A set is a mutable and unordered collection of unique elements.
#
# Features:
# - Sets are mutable.
# - Sets do not maintain a guaranteed element order.
# - Sets automatically remove duplicate elements.
# - Sets do not support indexing or slicing.
# - Set elements must be hashable.
# - Sets are created using curly braces {} or set().
#
# Syntax:
# set_name = {value1, value2, value3}


# ------------------------------------------------------------
# 4.1 CREATING SETS
# ------------------------------------------------------------

# s = {1, 2, 3, 4}
# print(s)

# Duplicate values are automatically removed.

# s = {1, 2, 2, 3, 3, 4}
# print(s)
# Output: {1, 2, 3, 4}
# Note: The displayed order is not guaranteed.


# IMPORTANT:
# An empty set cannot be created using {}.
# {} creates an empty dictionary.

# empty_dict = {}
# print(type(empty_dict))
# Output: <class 'dict'>

# To create an empty set, use set().

# empty_set = set()
# print(empty_set)
# Output: set()


# ------------------------------------------------------------
# 4.2 SET METHODS
# ------------------------------------------------------------

# Let's create two sets.

# s1 = {1, 2, 3, 4}
# s2 = {3, 4, 5, 6}


# A. add()
# Adds a single element to a set.

# s1.add(5)
# print(s1)


# B. update()
# Adds multiple elements from an iterable.

# s1.update([5, 6, 7])
# print(s1)


# C. remove()
# Removes a specified element.
# Raises KeyError if the element does not exist.

# s1.remove(2)
# print(s1)


# D. discard()
# Removes a specified element.
# Does not raise an error if the element does not exist.

# s1.discard(10)
# print(s1)


# E. pop()
# Removes and returns an arbitrary element.
# Sets do not have a guaranteed first or last element.

# s2.pop()
# print(s2)


# F. clear()
# Removes all elements from a set.

# s1.clear()
# print(s1)
# Output: set()


# ------------------------------------------------------------
# 4.3 SET MATHEMATICAL OPERATIONS
# ------------------------------------------------------------

# Set operations are useful for comparing collections
# and finding common or unique elements.

s1 = {1, 2, 3, 4}
s2 = {3, 4, 5, 6}


# A. UNION
# Combines all unique elements from both sets.
#
# Method: union()
# Operator: |

print(s1.union(s2))
# Output: {1, 2, 3, 4, 5, 6}

# Alternative:
# print(s1 | s2)


# B. INTERSECTION
# Returns only the common elements between two sets.
#
# Method: intersection()
# Operator: &

print(s1.intersection(s2))
# Output: {3, 4}

# Alternative:
# print(s1 & s2)


# C. DIFFERENCE
# Returns elements that exist in the first set
# but do not exist in the second set.
#
# Method: difference()
# Operator: -

print(s1.difference(s2))
# Output: {1, 2}

# Alternative:
# print(s1 - s2)


# D. SYMMETRIC DIFFERENCE
# Returns elements that exist in either set,
# but not in both sets.
#
# Method: symmetric_difference()
# Operator: ^

print(s1.symmetric_difference(s2))
# Output: {1, 2, 5, 6}

# Alternative:
# print(s1 ^ s2)


# ------------------------------------------------------------
# 4.4 SET RELATIONSHIP METHODS
# ------------------------------------------------------------

# A. issubset()
# Checks whether all elements of one set
# are present in another set.

# a = {1, 2}
# b = {1, 2, 3, 4}

# print(a.issubset(b))
# Output: True


# B. issuperset()
# Checks whether a set contains all elements
# of another set.

# print(b.issuperset(a))
# Output: True


# C. isdisjoint()
# Returns True if two sets have no common elements.

# x = {1, 2}
# y = {3, 4}

# print(x.isdisjoint(y))
# Output: True


# ------------------------------------------------------------
# 4.5 IMPORTANT SET NOTES
# ------------------------------------------------------------

# 1. Sets store only unique elements.
# 2. Sets are mutable.
# 3. Sets do not support indexing or slicing.
# 4. Set elements must be hashable.
# 5. Lists and dictionaries cannot be direct set elements.
# 6. add() adds one element.
# 7. update() adds multiple elements.
# 8. remove() raises KeyError for a missing element.
# 9. discard() does not raise an error for a missing element.
# 10. pop() removes an arbitrary element.
# 11. union() combines unique elements.
# 12. intersection() finds common elements.
# 13. difference() finds elements present only in one set.
# 14. symmetric_difference() finds elements not shared.
# 15. Sets are useful for removing duplicates and
#     performing mathematical set operations.


# ============================================================
# 5. COMPARISON OF PYTHON COLLECTIONS
# ============================================================

# ------------------------------------------------------------
# Collection   Mutable   Ordered   Duplicates   Syntax
# ------------------------------------------------------------
# List         Yes       Yes       Yes          []
# Tuple        No        Yes       Yes          ()
# Dictionary   Yes       Yes*      Keys: No     {}
# Set          Yes       No        No           {}
# ------------------------------------------------------------
#
# * Dictionaries preserve insertion order in Python 3.7+.
#
# Important:
# - Dictionary values can contain duplicates.
# - Dictionary keys must be unique.
# - Sets do not support indexing.
# - A single-element tuple requires a trailing comma.
# - An empty set must be created using set().


# ============================================================
# 6. END OF PYTHON COLLECTIONS
# ============================================================
