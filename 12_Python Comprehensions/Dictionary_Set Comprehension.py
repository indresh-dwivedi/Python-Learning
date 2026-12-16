# Set Comprehensions..

# Creates a set using a single line.
# Uses curly braces.
# Automatically removes duplicate values.
# Supports transformations and filtering.
# Set elements must be hashable.

# Syntax: {exorssion for item in iterable}

tags = ["Python", "Java", "python", "JAVA"]

unique_tags = {tag.lower() for tag in tags}
print(unique_tags)

# Traditional Approach

tags = ["Python", "Java", "python", "JAVA"]
unique_tags = set()

for tag in tags:
    unique_tags.add(tag.lower())

print(unique_tags)

# Dictionary Comprehensions..

# Creates a dictionary in one line.
# Uses {key : value} syntax.
# Generates a key-value pair for each iteration.
# Useful for creating lookup tables.
# Duplicate keys overrite earlier values.

# Syntax: {key:value for item in iterable}

fruits = ["apple", "banana", "mango"]

lengths = {fruit: len(fruit) for fruit in fruits}
print(lengths)

# Tradutional Approach

fruits1 = ["apple", "papaya", "BlueBary"]

lengths2 = {}

for fruit in fruits1:
    lengths2[fruit] = len(fruit)

print(lengths2)

# Creating Dictionaries using zip..

# zip() combines elements from multiple iterables.
# Pairs elements based on their positions.
# Useful for converting two lists into a dictionary.
# Stops when the shortest iterable ends.

keys = ["name", "age", "city"]
values = ["Indresh", 26, "Kannauj"]

data = {k: v for k, v in zip(keys, values)}
print(data)

data2 = dict(zip(keys, values))
print(data2)

# Inverting a Dictionary..

# Swaps the keys and values.
# Uses .items() to access existing pairs.
# Useful for reverse lookups.
# Original values must be hashable.
# Duplicate original values cause key collisions.

codes = {
    "IN": "India",
    "US": "USA",
    "JP": "Japan"
}

reverse_lookup = {country: code for code, country in codes.items()}

print(reverse_lookup)
