# Functions as Objects.....

# In Python, functions are also objects.
# def creates a functional object.
# A function name refers to that object.
# Functions can be
#    - assigned to vvariables
#    - passed as arguments
#    - returned from other functions

def greet():
    print("Ram Ram Ji")

say_hello = greet

say_hello()

# Inner Function.....

# A function defined inside another function is an inner function.
# It is called when the outer function executes its def statement.
# It can access variables from its enclosing function.
# It's name is not directly available outside the outer function.
# This behaviour follows Python's lexical scoping rules.

def outer():
    name = "Indresh Dwivedi"
    def inner():
        print(name)

    inner()

outer()

#.....Closures.....

# A closure is an inner function that remembers variables from its enclosing scope.
# These variables remain accessible even after the outer function returns.
# Returning an inner function can create a closure.
# Each factory call can create an independent closure.
# Useful for creating customised functions.

def make_multiplier(factor):
    def multiply(num):
        return num * factor

    return multiply

double = make_multiplier(2)
triple = make_multiplier(3)

print(double(5))
print(triple(5))

# Practical Use: Configurable Functions

# Closures can remember configuration values.
# Avoid passing the same argument repeatedly.
# Useful for logging, formatting and validation.
# Different closures can have different configurations.

def create_logger(tag):
    def log(message):
        print(f"[{tag}] {message}")

    return log

info_logger = create_logger("INFO")
error_logger = create_logger("ERROR")

info_logger("Server Started")
error_logger("Connection Failed")

print(info_logger.__closure__)
print(error_logger.__closure__)

# Modifying outer variables...

# Inner functions can read enclosing variables.
# Assignment normally makes a name local to the inner function.
# nonlocal allows rebinding a variable from an enclosing function.
# Useful for maintaining state across calls.
# Each new closure can maintain separate state.

def create_counter(init):
    count = init

    def increment():
        nonlocal count
        count = count + 1
        return count

    return increment

test = create_counter(50)
print(test())
print(test())
print(test())
print(test())
print(test())
