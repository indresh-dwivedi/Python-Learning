# A for loop repeats code for each item in an iterable.
# Useful when processing sequences or repeating code a fixed number of times.
# Python automatically move to the next item.
# No need to manually update a counter.

s = "Apple"

# <Apple, state=1>
for c in s:
    print(c)

# ...Generating Numbers using range()...

# range() represents a sequence of integers.
# Commonly used with for loops.
# Does not create a full list of numbers in memory.
# Supports three forms
# (1) range(stop)
# (2) range(start, stop)
# (3) range(start, stop, step)

# (1)range(stop) -> starts from 0 by default
#               -> stops before stop
#               -> default step is 1

# for i in range(5):
#     print(i)
    
# (2) range(start, stop) -> starts from start inclusive
#                        -> ends before stop
#                        -> default step is 1

# for i in range(2, 6):
#     print(i)

# (3) range(start, stop, step)
#     -> step controls the difference between consecutive numbers
#     -> a positive step moves forward
#     -> a negative step moves backward
#     -> step cannot be 0

# for i in range(0, 10, 2):
#     print(i)

# for i in range(5, 0, -1):
#     print(i)

#........

# ...The repeat pattern...

# Use when an action must run a fixed number of times.
# The loop variable may not be needed.
# _ is the conversion for an unused variable.

# for _ in range(3):
#     print("Keep Learning...")


# ...The accumulator pattern...

# Used to calculate running totals.
# Initialize an accumulator before the loop.
# Update it during each iteration.
# The final result is available after the loop.

total = 0

for num in range(2, 101, 2):
    total = total + num
print(f"Sum of even numbers from 1 to 100 is: {total}")
