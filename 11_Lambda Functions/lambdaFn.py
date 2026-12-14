# A Lambda is a small function without a name.
# Created using the lambda keyword.
# Useful for short, one-time operations.
# Can accept multiple arguments.
# Contains only one expression.
# Automatically returns the result.
# Lambda functions are function objects, just like functions created with def.

# Syntax --> lambda arguments: expression

def multiply_def(a, b):
    return a * b

multiply_lambda = lambda a, b: a * b

print(multiply_def(4, 5))
print(multiply_lambda(5, 6))

# Sorting data using lambda...

# sorted() arranges elements in order.
# Tuples are sorted by their first element by default.
# The key parameter changes the sorting rule.
# Lambda can extract the value used for sorting.
# reverse=True sorts in descending order.

students = [
    ("Indresh", 88),
    ("Anshika", 85),
    ("Pari", 95)
]

res1 = sorted(students)
print(res1)

res2 = sorted(students, key=lambda t: t[1])
print(res2)

res3 = sorted(students, key=lambda t: t[1], reverse=True)
print(res3)

# Filtering data using lambda...

# filter() select elements based on a condition.
# Takes a function and an iterable.
# Keeps elements when the condition is truth.
# Returns a lazy iterator.
# Use list() to convert the result into a list.

numbers = [6, 10, 12, 18, 20]

result = filter(lambda x: x % 6 == 0, numbers)
print(list(result))


# Lambda Limitations...

# Only one expression is allowed.
# Cannot contain return statements.
# Cannot use regular if, for or while statements.
# Condition expressions (if...else) are allowed.
# Function calls are allowed.
# Complex logic is better writing using def.
# Difficult to debug.

