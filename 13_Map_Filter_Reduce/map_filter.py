# Python provides map() and filter() to process collections without writing explicit loops.
# map() -> transforms elements.
# filter() -> selects elements based on a condition.
# Both accepts functions as arguments.
# Both returns lazy iterators, not lists.
# Useful for writing reusable and memory-efficient code.


# Transforming data with map()....

# Applies a function to every element of an iterable.
# Returns a map object(iterator).
# Results are generated only when requested.
# Use list() to convert the result into a list.
# The original collection remains unchanged.

# Syntax: map(function, iterable)

def square(x):
    return x ** 2

numbers = [1, 2, 3, 4, 5]

result = map(square, numbers)

print(result)
print(list(result))


# Filtering data with filter()...

# Keeps elements that satisfy a condition.
# Takes a function that checks each element.
# Keeps values when the function returns a truthy result.
# Returns a lazy filter iterator.
# Passing 'None' removes falsy values like 0, "" and None.

# Syntax: filter(function, iterable)

def is_even(x):
    return x % 2 == 0

numbers = [1, 2, 3, 4, 5]
result = filter(is_even, numbers)
print(list(result))

#....
nums = [0, 1, "Hello", "", False]

res = filter(None, nums)
print(list(res))

# Combining with lambda expressions

# map() and filter() can use lambda functions.
# Useful for short, one-time operations.
# Avoids defining separate functions using def.
# Making Simple transformations and conditions concise.

numbers1 = [1, 2, 3, 4, 5]

squares = map(lambda x: x ** 2, numbers1)

evens = filter(lambda x: x % 2 == 0, numbers1)

print(list(squares))
print(list(evens))


# When to use functional tools...

# Useful for existing Functions
# Return lazy iterators
# Separates transformation and filtering
# Good reusable operations

names = ["monu", "isha", "anshika"]

r1 = [name.upper() for name in names]
print(r1)

r2 = map(str.upper, names)
print(list(r2))


# Lazy Evaluation...

# map() and filter() do not process all elements immediately.
# Elements are processed when the iterator is consumed.
# This saves memory when working with large datasets.
# Once consumed, an iterator cannot be restarted immediately.

# Note -> The iterator remembers its position, so previously consumed values are not produced again.

nums1 = [1, 2, 3]

res1 = map(lambda x: x * 2, nums1)

print(next(res1))
print(next(res1))
print(next(res1))
# print(next(res1)) # Error

res2 = map(lambda x: x * 2, nums1)
print(list(res2))
