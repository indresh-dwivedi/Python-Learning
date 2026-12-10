# A function is a reusable block of code, used to avoid writing same code repeatedly.
# Makes code clean, modular, and easy to maintain.
# Defined using the def keyword.
# Function body must be indented.
# Code inside a function runs only when it is called.
# A docstring(""" ... """) can explain what a function does.

def make_tea():
    print("Take a utensil")
    print("Pour 2 cups of water")
    print("Take 2 spoons of sugar")
    print("Take 2 spoons of tea")

# make_tea()

# Parameters VS Arguments

# Parameters : Variable written in function definition.
# Arguments: Actual value passed during a function call.

# def greet(name):
#     print(f"Hello {name}")

def greet(name="Monu"):
    print(f"Hello {name}")

# greet("Indresh")
# greet()


# ...Returning Values with return...

def calculate_area(length, width):
    area = length * width
    return area

# result = calculate_area(10, 20)
# print(result)


#...Function Execution flow & scope...

# Python executes statements top to bottom.
# When a function is called, control moves to its body.
# After execution, control returns to the caller.
# Local variables are defined inside functions and cannot be accessed directly outside their function.
# Global variables are defined outside functions.
# Local scope helps avoid unwanted variable conflicts.

def some_fn():
    glob_result = 100
    result = 20
    print(result)
    return result

glob_result = 20
x = some_fn()
print(glob_result)

if True:
    some_random_variable = 1000

print(some_random_variable)


#...Recursion...

# Recursion means a function call itself.
# Used to solve problems by breaking them into smaller versions.
# Every recursive function needs:
#    - Base Case : stops recursion
#    - Recursive Case : calls the function again
# Each recursive call has its own local variables.
# Missing a base case can cause a RecursionError.
# Each call reduces n until the base case is reached.

def print_magic(n):
    # Base Case
    if n == 0:
        return

    print(n, 'a' * n)
    print_magic(n - 1)

print_magic(5)

# Note ->> Functions helps us follow the DRY principle: "Don't Repeat Yourself". Making Python code easier to reuse, test and maintain.

