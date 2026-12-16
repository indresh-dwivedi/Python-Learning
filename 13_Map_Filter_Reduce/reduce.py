# reduce() combines multiple values into one final result.
# It processes elements one by one.
# Uses an accumulator to store the intermediate result.
# Available in the functools module.

# Syntax: reduce(function, iterable, initializer)

# - function: combines two values.
# - iterable: collection to process.
# - initializer: optional starting value.
# - without an initializer, the first element becomes the accumulator.
# - returns a single result.

from functools import reduce

nums = [1, 2, 3, 4, 5]

def multiply(acc, item):
    print(f" Accumulator: {acc}, Item: {item}")
    return acc * item

result = reduce(multiply, nums)
print(result)

# The initializer argument..

nums1 = [1, 2, 3]

def add(acc, item):
    return acc + item

result1 = reduce(add, nums1, 100)
print(result1)

# Non-numeric aggregation...

# reduce() is not limited to numbers.
# It can combine strings, lists, dictionaries, and other objects.
# The combining function decides the result.

words = ["Python", "is", "Powerful"]

sentence = reduce(lambda a, b: a + " " + b, words)
print(sentence)

print(" ".join(words))
