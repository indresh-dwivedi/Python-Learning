import dis

# List Comprehension is shorter way of create lists.
# It combines a for loop and list creation.
# Useful for transforming existing data.
# Reduces repititive code.
# Always creates a new list.

# Traditional Approach..
numbers = [2, 4, 6, 8, 10]
square = []

for num in numbers:
    square.append(num ** 2)

print(square)

# List Comprehension Approach..
nums = [1, 2, 3, 4, 5]

squares = [num ** 2 for num in nums]
print(squares)

# List Comprehension Syntax:

# [expression for item in iterable]
# - expression: what to store in the list
# - item: current element
# - iterable: source of elements
# - for: iterates through the source

# Transforming Data..

# - Expressions can perform different operations.
# - Can use string methods and function calls.
# - Each element is processed individually.

names = ["indresh", "anshika", "isha"]

result = [name.upper() for name in names]
print(result)

# Changing data types..

# - Input and Output types can differ.
# - Useful for converting data formats.
# - Commonly called mapping.

years = [1994, 1999, 2001, 2011, 2014]

labels = [str(year) for year in years]
print(labels)

# Performance and Readability..

# - Usually faster than equivalent for loops.
# - Avoids explicitly calling append() in every iteration.
# - Uses less code for simple transformations.
# - Prefer comprehensions for straight forward logic.
# - Use regular loops when logic becomes complex.

def f1():
    squares = []

    for num in nums:
        squares.append(num ** 2)


def f2():
    squares = [num ** 2 for num in nums]

print("..........f1..........")
print(dis.dis(f1))

print("..........f2..........")
print(dis.dis(f2))
