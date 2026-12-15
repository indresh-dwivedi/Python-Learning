# Filtering with if..

# Used to select specific elements from a collection.
# Add if after the for clause.
# Only elements satisfying the condition are included.
# The resulting list can be shorter than the original.

times = [50, 120, 80, 200, 150]

slow = [t for t in times if t > 110]
print(slow)

# Syntax: [expression for item in iterable if codintion]


# Conditional Expression (if-else)..

# Used to choose an output value based on a condition.
# Write if-else before the for clause.
# Every input produces one output.
# No elements are removed.

# Note --> Filtering 'if' removes unwanted elements, whereas conditional 'if-else' replace values.

# Syntax: [expr_if_true if condition else expr_if_false for item in iterable]

scores = [90, 92, 80, 64, 32, 98, 30]

result = ["pass" if score > 40 else "fail" for score in scores]

print(result)


# Flattening nested lists..

# Used to convert a nested list into a single list.
# Require multiple for clauses.
# The first loop selects an inner list.
# The second loop extracts its elements.
# Order of elements is preserved.

# Syntax: [item for group in collection for item in group]

# Traditional approach
matrix = [[1, 2], [3, 4], [5, 6]]
result = []

for row in matrix:
    for item in row:
        result.append(item)

print(result)

# New Approach
mat = [[1, 2], [3, 4], [5, 6]]

flat = [item for row in mat for item in row]
print(flat)


# Nested Loops for combinations..

# used to generate all possible pairs.
# Uses multiple independent for clauses.
# Each element of the first line pairs with every element of the second.
# Total combinations: len(list1) * len(list2)

# Syntax: [(a, b) for a in list1 for b in list2]

colors = ["Black", "White"]
sizes = ["S", "M", "L","XL", "XXL"]
pairs = [(c, s) for c in colors for s in sizes]

print(pairs)

# using traditional approach

colors = ["Red", "Blue"]
sizes = ["S", "M", "L"]

combination = []

for c in colors:
    for s in sizes:
        combination.append((c, s))

print(combination)

# Readability Limit..

# Avoid overly complex comprehensions.
# Too many loops and conditions make code harder to understand.
# Prefer normal loops for complicated logic.
# Readability is more important than writing fewer lines.

matrix = [[1, 2], [3, -4], [5, 6]]

result = []

for row in matrix:
    for item in row:
        if item > 0 and item % 2 == 0:
            result.append(item)

print(result)

# Using List Comprehensions
result = [item for row in matrix for item in row if item > 0  and item % 2 == 0]

print(result)
