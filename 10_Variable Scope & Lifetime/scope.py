# ...What is Scope...

# Scope defines where a variable can be accessed.
# It prevents variables from interfering with each other.
# Python searches different scopes to find a variable.
# There is mainly 3 Scopes:
# (1) Local - Inside a function
# (2) Global - At the module level
# (3) Built-in - Predefined Python names

def calculate():
    percent = 90
    print(percent)

calculate()
# print(percent) # NameError

#.....
APP_NAME = "Python Course"

def welcome():
    print(f"Welcome to the {APP_NAME}")

def status():
    print(f"Currently running {APP_NAME}")

welcome()
status()

#.....
score = 0

def calculate():
    score = 10
    print(f"From inside the function: {score}")

calculate()
print(f"From module level: {score}")

#.....
counter = 0

# def increment():
#     global counter
#     counter = counter + 1

def better_increment(counter):
    counter = counter + 1
    return counter

counter = better_increment(counter)
counter = better_increment(counter)
counter = better_increment(counter)

print(counter)

# Note -->> Scope controls where a name is accessible, while lifetime describes how long a name or object remains alive. They are related but not the same thing.
