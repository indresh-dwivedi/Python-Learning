# Variables are names used to access data. In Python, Variables act like lables, not boxes.
# A Variable refers to an object in memory. 
# Multiple variables can refer to the same object.

score = 100
name = "Indresh Dwivedi"

print(score)
print(name)

# id() gives an object's identity.
# is checks whether two references point to the same object.

score = 18
score1 = 18
#score1 = score1 + 1
print(id(score))
print(id(score1))
print(score is score1)

# type() to check an object's type
new_score = 100
price_product = 90.5
product_name = "IPhone"

print(type(new_score))
print(type(price_product))
print(type(product_name))

product_multi_task_variable = 100
print(type(product_multi_task_variable))
product_multi_task_variable = "monu"
print(type(product_multi_task_variable))

# ...variable naming rules...
#
# - names are case-sensitive
# - cannot start with a digit
# - can use letters, digits and _ 
# - cannot use reserved keywords
# - No spaces or special symbols like @, -
#
