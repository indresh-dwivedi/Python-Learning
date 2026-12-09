# A set stores unique elements.
# Duplicate values are automatically removed.
# Sets are unordered and do not support indexing.
# Useful for checking existence and comparing data.
# Similar to dictionaries, but without values associated with keys.

student = {
    "Indresh",
    26,
    "Python"
}

#...Defining a set...

# - use {} with elements to create a set.
# - use set() to create a empty set.
# - Duplicate elements are stored only once.
# - set() can convert lists, tuples,etc into sets.
# - Set elements must be hashable(e.g, strings, numbers, tuples containing only hashable elements).
# - Sets are mutable, but their elements must be hashable.

colors = {
    "red",
    "green",
    "orange"
}

print(colors)
print(type(colors))

numbers = set([1, 2, 3, 2])
print(numbers)

a = {}
b = set()

print(type(a)) # dict
print(type(b)) # set

# Membership Testing

# - use "in" to check whether an element exists.
# - use "not in" to check whether it is absent.
# - Sets use hashing for fast lookups.
# - Average lookup time is constant.

blocked = {
    "user1",
    "user2",
    "user3"
}

print("user2" in blocked) # True
print("user1" not in blocked) # False

#...Mathematical Set Operations...

# Union(|) - All unique elements from both sets.
# Intersection (&) - Elements common to both sets.
# Difference (-) - Elements in A but not in B.
# Symmetric Difference (^) - Elements present in only set(excluding common elements).

a = {1, 2, 3}
b = {3, 4, 5}

print(a | b) # {1, 2, 3, 4, 5}
print(a & b) # {3}
print(a - b) # {1, 2}
print(a ^ b) # {1, 2, 4, 5}


#...Modifying Sets...

# Sets can be changed after creation.
# .add() - adds one element
# .remove() - removes an element, raises KeyError if missing.
# .discard() - removes an element, no error if missing.
# Adding an existing element has no effect.

users = {"Monu", "Indresh"}

users.add("Isha")
users.remove("Monu")
users.discard("Monu")

print(users)

# Practical Application : Deduplication

# - Sets automatically remove duplicates.
# - Convert a list into a set using set().
# - convert it back into list() if needed.
# - Original order is not preserved.
# - Useful for cleaning datasets.

fruits = [
    "apple",
    "banana",
    "orange",
    "apple",
    "chiku"
]

print(fruits)
unique_fruits = set(fruits)
print(unique_fruits)

new_fruits = list(unique_fruits)
print(new_fruits)
