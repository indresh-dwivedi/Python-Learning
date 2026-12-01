# A string(str) stores text use single('') or double("") quotes. both work the same way, choose quotes to avoid conflicts with text inside.

name = "Indresh"

message = "Let's Learn The Python❤️"

print(name)
print(message)

quote = "Let's Learn The Python❤️"
print(quote)

print(quote is message)

# ... String Concatenation ...
first_name = "Indresh"
last_name = "Dwivedi"

channel_name = first_name + " " + last_name
print(first_name)
print(last_name)
print(channel_name)

print(id(first_name))
print(id(last_name))
print(id(channel_name))

# ... String Indexing and Length ...
# Each character has an index and it starts at 0.
# Nagative indexing counts from the end .
# Use [] to access a character
# len() returns the number of characters

print(channel_name[8])
print(channel_name[-3])
print(len(channel_name))

# ... String Slicing ...
# Slicing extracts part of a string
# Syntax: string[start:stop]
# start is included, stop is excluded
# Missing start means beginning, missing stop means end
# [:] returns the full string

name = "Monu"
print(name[1:3]) # on
print(name[:3]) # Mon
print(name[1:]) # onu
print(name[:]) # Monu
print(name[-4:-2]) # Mo

# ... String Immutability ...
# Strings are immutable, characters cannot be changed directely.
# Changing an index raises TypeError.
# To make changes, create a new string, the original string remains unchanged

name2 = "Monu"
#name2[0] = 'S' # TypeError
print(name2)


# ...Built-in String Methods

courses = "  Python, Go, JavaScript   "
spaces_removed_from_left_right = courses.strip()
print(courses)
print(spaces_removed_from_left_right)

upper_case = courses.upper()
print(upper_case)

replaced_Go = courses.replace("Go", "Java")
print(replaced_Go)

list_of_courses = courses.split(",")
print(list_of_courses)


# ...Formatted String...
# f-strings insert values into text.
# Add f before the quotes.
# Use {} for variables.
# Expressions can also be used inside {}.
# Makes dynamic messages easy to read.
name = "Indresh"
age = "26"

# print("My name is " + name + " and My age is " + age)

print(f"My name is {name} and My age is {age}")
