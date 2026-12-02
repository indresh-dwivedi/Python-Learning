# Type conversion means changing data from one type to another.
# Python does not automatically convert every data type.
# Type conversion helps us perform operations between compatible types.
# Two types of conversions
# - Implicit : Python converts automatically
# - Explicit : Programmer converts manually

# ...Implicit Type Conversion (Coercion)...
# Python automatically converts compatible types.
# Commonly happens between int and float.
# Usually convert int to float during mixed arithmetic.
# Helps preserve fractional values.

a = 2
b = 10.5

print(a + b) # 12.5

# ...Explicit Type Conversion (Casting)...
# Conversion performed manually by the programmer
# Uses python built-in functions
# Useful when working with user input or different data types.

a1 = "10"
b1 = 20

print(int(a1) + b1) # 30

# ...Converting to Strings - str()...
# Converts values into their string representation
# Useful for combining numbers with text
# Does not change the original variable
rank = 18
message = "I am studying from a channel with a rank of " + str(rank)

print(message)

# ...Converting to numbers - int(), float()...
# int() converts valid values into integers
# float() converts valid values into floating-point numbers
# Useful when input() returns strings
rate = "90.5"
quantity = "30"

total_price = float(rate) * int(quantity)
print(total_price)

# val = int("1$")
# print(val) # ValueError

val = int(float("19.99"))
print(val) # 19

# ...Float to Integer...
# int() removes the fractional part, it does not round the number.
# Truncation always happens toward Zero.
# round() is used for rounding

x = 3.98
print(round(x, 0)) # 4.0
print(int(x)) # 3

# ...Banker's rounding...
# Python uses round half to even for exact halfway values.
# The nearest even integer is selected.
# Helps reduce bias across many calculations.

v1 = round(2.5, 0) # 2.0
v2 = round(3.5, 0) # 4.0
print(v1)
print(v2)

# ...Boolean Conversion - bool()...
# Every python value has a truth value.
# bool() converts values to True or False.
# Falsy: 0,"", [], None.
# Truthy: Non-zero numbers, non-empty strings, and most other objects.
print(bool(0)) # false
print(bool(1)) # true
print(bool(-1)) # true
print(bool("")) # false
print(bool(" ")) # true
print(bool("Indresh Dwivedi")) # true

print(bool("False")) # true
