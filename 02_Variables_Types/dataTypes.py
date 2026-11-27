# Every value in python has a data type. A data type tells python what kind of value an object represents.
# Python automatically determines the type when an object is created.
# We can inspect this using type().

import sys 
import math

# Integers (int)
age = 26
temperature = -10
population = 1_500_000_000
print(population)

large_number = 2 ** 100
print(large_number)
print(type(large_number))

print(sys.float_info.max) # largest number

# float practice
price = 50_000.0
marks = 89.5
small = 3.2e-5 # 3.2 * 10^-5
large = 6.1e23

print(price)
print(marks)
print(small)
print(large)

marks = 0.1 + 0.2
print(marks == 0.3)
print(marks)

marks = 0.12 + 0.23
print(marks) # 0.35
marks_new = round(marks, 1)
print(format(marks, ".17f")) # 0.34999999999999998
print(marks_new)
print(format(marks_new, ".17f")) # 0.29999999999999999

marks = 0.1 + 0.2
print(marks == 0.3) # false
print(0.1 + 0.2) # 0.30000000000000004
marks = 0.30000000000000004
print(abs(marks - 0.3)) # 5.551115123125783e-17
# float comparison
print(abs(marks - 0.3) < 1e-6) # true
print(math.isclose(marks, 0.3)) # true

#....Boolean....
# Boolean values represents logical truth. There are only two values: true and False
# Python is case-sensitive: use T and F
# Booleans are commanly used by comparisons
# Python's bool is a subclass of int: True behaves numerically like 1, and False like 0.

is_IndreshDwivedi_goodPerson = True
print(type(is_IndreshDwivedi_goodPerson))
