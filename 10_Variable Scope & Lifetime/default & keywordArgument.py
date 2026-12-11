#...Default & Keyword Arguments...

# Functions can accept both required and optional inputs.
# Default arguments make parameters optional.
# Keyword arguments let us pass values using parameter names.
# Both make functions more flexible and reliable.


# Default Arguments.....

# A default value is assigned while defining a function.
# Python uses it when the caller skip that argument.
# Passing a value overrides the default.
# Required parameters must come before default parameters (for positional parameters).

def create_profile(username,  role="Backend Engineer"):
    print(f"Hi I am {username} and I want to become a {role} ")

create_profile("Indresh")
create_profile("Indresh", "Full Stack Software Engineer")

print(create_profile.__defaults__)

# Keyword Argument.....

# Arguments are normally passed by position.
# Keyword Arguments are parameter names.
# Their order can be changed.
# They make function calls easy to undersatnd.

def pet_info(name, animal, age):
    print(name, animal, age)

pet_info("Shadow", "Dog", 1) # Positional Argument
pet_info(name="Speed", animal="Tiger", age=5) # Keyword Argument


# Mixing Positional and Keyword Arguments.....

# Both types can be used in one function call.
# Positional arguments must come before Keyword arguments.
# A parameter cannot receive multiple values.

def calculate_total(price, tax, discount):
    return price + tax - discount

total = calculate_total(100, tax=8, discount=5) # valid
print(total)
# calculate_total(100, price=100, tax=5) # TypeError
# calculate_total(tax=8, 100, discount=5) # Syntax Error


# Mutable Default Argument Trap.....

# Default values are evaluated once, when the function is defined.
# Mutable defaults like [], {} can retain changes.
# Multiple calls may share the same default object.
# This can cause unexpected results.

def add_student(name, students=[]):
    students.append(name)
    return students

print(add_student("Indresh")) # ['Indresh']
print(add_student("Jitendra")) # ['Indresh', 'Jitendra']
print(add_student("Anshika")) # ['Indresh', 'Jitendra', 'Anshika']

# Safe Solution: Using None

# Use None instead of a mutable default.
# Check for None inside the function.
# Create a fresh list when needed.
# Each call then gets its own list.

def add_student_2(name, students=None):
    if students is None:
        students = []

    students.append(name)
    return students

print(add_student_2("Pari"))
print(add_student_2("Sadhya"))
print(add_student_2("Raghav"))
