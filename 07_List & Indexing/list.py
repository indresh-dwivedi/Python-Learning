# A List stores multiple values in a single variable.
# Lists maintain the order of elements.
# Lists can contain duplicate values.
# Lists are mutable (Elements can be changed) and dynamic (can grow or shrink).
# Lists can store different data types.

#...Creating Lists...

# using square bracket [] to create a list, seperate elements using commas.
# Lists can contain same or different data types.
# An empty list contains no elements.

numbers = [10, 20, 30, 40]
print(numbers)

mixed_types = [18, "Virat", 9.6, True]
print(mixed_types)

empty_list = []
print(empty_list)

print(type(numbers))
print(type(mixed_types))
print(type(empty_list))

#...Accessing elements by Index...

# Every element has a position called an index.
# Python uses zero-based indexing.
# The first element has index 0 and last element has index len(list)-1.
# Invalid indexes raise an IndexError.

colors = ["Red", "Blue", "Green", "Orange"]

print(colors[1]) # Blue
print(colors[len(colors)-1]) # Orange
# print(colors[100]) # IndexError

#...Negative Indexing...

# Negative Indexes access elements from the end.
# -1 refers to the last element, -2 refers to the second last element.
# Useful when the list length is unknown.

print(colors[-2]) # Green
print(colors[-4]) # Red


#...Slicing Lists...

# Slicing extracts a portion of a list.
# Syntax: list[start:stop:step]
# start is inclusive, stop is exclusive, and step controls how many positions to jump.
# Default step is 1.
# Slicing creates a new list.

numbers = [10, 20, 30, 40, 50, 60]

print(numbers[0:3]) # [10, 20, 30]
print(numbers[2:5]) # [30, 40, 50]
print(numbers[:3])  # [10, 20, 30]
print(numbers[3:])  # [40, 50, 60]
print(numbers[::2]) # [10, 30, 50]
print(numbers[::-1])# [60, 50, 40, 30, 20, 10]


#...Modifying Lists(Mutaility)...

# Lists are mutable.
# Elements can be changed using their indexes.
# Multiple elements can be replaced using slice assignment.
# Modifying a list does not change its identity.
# id() helps verify that the same list object is being used.

roles = ["Actor", "Producer", "Director"]

print("Roles: ")
print(roles)
print("Id:")
print(id(roles))
roles[0] = "Tutor"
print(roles)

roles[1:3] = ["Cricketer", "Designer"]
print(roles)
print(id(roles))
