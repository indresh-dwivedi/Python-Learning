# A Tuple is an ordered and immutable collection.
# It can store multiple values of different data types.
# Once Created, its element cannot be replaced, added or removed.
# Useful for storing related data that should remain fixed.
# Tuples allow duplicate values.
# Tuples are commonly written using ().
# Elements are separated by commas.
# Technically, commas create tuples, not parenthesis (except for empty tuples)

empty = ()
user = (101, "Indresh", True)
print(empty)
print(user)
print(type(user))

user2 = 102, "Isha", False
print(user2)
print(type(user2))

# ...Immutability in Tuples...

# Tuples elements cannot be reassigned.
# Supports indexing slicing, just like list.
# Trying to modify an element raises TypeError.
# Helps prevent accidental changes.

dimention = (1920, 1080)
print(dimention[1])
print(dimention[-1])
print(dimention[0:])

# dimention[0] = 2000 # TypeError

data = (10, [20, 30])

print(data[0])
print(data[1])
data[1].append(40)
print(data)

#...Single Element Tuple...

# A single element tuple requires a trailing comma.
# Without the comma, Python treats the value as a normal expression.

a = (30)
b = (40,)

print(type(a)) # int
print(type(b)) # tuple

#...Tuple Packing and Unpacking...

# 1. Tuple Packing
# - Combines multiple values into one tuple
# - Parentheses are optional

coordinates = 10, 20
print(coordinates)
print(type(coordinates))

# 2. Tuple Unpacking
# - Extracts tuple values into separate variables
# - Normally, the number of variables must match the number of elements

coordinates = (10, 20)

x, y = coordinates
print(x)
print(y)

#...Swapping Variables...

# Python allows swapping values without a temporary variable.
# Uses packing and unpacking.

a = 10
b = 20
print(a, b)

a, b = b, a
print(a, b)

#...Tuples as records...

# Useful for grouping related information.
# Each position has a specific meaning,
# Can contain different data types.
# Unpacking makes the value easier to work with.

student = (1, "Indresh", 98.2)
id_student, name, percent = student

print(id_student, name, percent)

# List VS Tuples

# - Use list when data needs to change.
# - Use tuple when the structure and element references should remain fixed.
