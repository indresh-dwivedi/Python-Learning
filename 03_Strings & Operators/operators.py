#...Operator...
# - A symbol or keyword used to perform an operation

#...Operand...
# - A value on which an operator works

# ...Arithmetic Operators...

print(10 + 20)
print(10 * 20)
print(10 / 20) # true division
print(10 // 3) # floor division
print(2 ** 4)  # 2 power 4 => 16


# ...Comparison Operators...

age = 20
print(age >= 18)
print(age == 18)
print(age != 18)

# ...Logical Operators...

runs_in_test = 9230
retired = True

print(runs_in_test >= 9000 and retired)
print(runs_in_test >= 10000 or retired)
print(not retired)

# Operators Precedence
print(3 + 2 * 5) # 13
print((3 + 2) * 5) # 25
  