# A Dictionary stores data as key-value pair.
# Each key acts as a label for its values.
# Unlike lists, dictionaries use keys instead of indexes.
# Useful for storing structured data like user profiles, products, etc.
# Dictionaries are mutable.

student = {
    "name": "Monu",
    "age": 21,
    "course": "Python"
}

# ...Defining a dictionary...

# Created using curly braces {}.
# Keys and values separated by collan (:).
# Each pair is separated by comma.
# Keys must be unique and hashable (strings, numbers, tuples of hashable values).
# Values can be of any types.
# Python 3.7+ dictionaries maintain insertion order.

product = {
    "name": "Keyboard",
    "price": 800,
    "in_stock": True
}

print(product)
print(type(product))

data = {
    "name": "Monu",
    "name": "Isha"
}

print(data)

#..Accessing Values in Dictionary(Looking up data)

# Access values using dictionary[key].
# Keys replace numeric indexes.
# Missing keys raise a KeyError.

product = {
    "name": "Laptop",
    "price": 55000,
    "in_stock": True
}

print(product["name"])
print(product["price"])
print(product["in_stock"])
# print(product["brand"]) # KeyError

# ...Safe Access...

# .get()
# - Returns the value if the key exists
# - Returns None if the key is missing
# - Can provide a custom default value

print(product.get("brand")) # None
print(product.get("brand", "Unknown")) # Unknown


#...Inserting and Updating Data...

settings = {
    "version": "1.0.0"
}

settings["version"] = "2.0.0"
settings["language"] = "EN"

print(settings)

# Checking for keys

# - use "in" to check whether a key exists.
# - Returns True or False.
# - Helps avoid KeyError.
# - "in" checks keys, not values.

course_inventory = {
    "python": 4,
    "dsa": 2
}

print(course_inventory)

if "dsa" in course_inventory:
    course_inventory["dsa"] = 4

print(course_inventory)

#...Iterating over dictionaries...

# - A for loop iterates over keys by default.
# - .keys() gives all keys.
# - .values() gives all values.
# - .items() gives key-value pairs.

scores = {
    "monu": 90,
    "pari": 93,
    "raghav": 96
}

# for v in scores:
#     print(v)  
#     print(scores[v])

for v in scores.keys():
    print(v)

for v in scores.values():
    print(v)

for k, v in scores.items():
    print(k, v)

print(scores.items())
