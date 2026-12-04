temperature = 45

if temperature > 40:
    print("Stay Hydrated")
    print(f"Temperature is {temperature}")

print("Program Completed")

#.....
age = 20

if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")

#.....
ratings = 800

if ratings >= 900:
    print("Great Cricketer")
elif ratings >= 800:
    print("Good Cricketer")
elif ratings >= 700:
    print("Average Cricketer")
else:
    print("Bad Cricketer")

#........

has_studied_prog_lang = True
has_studied_topic_wise_dsa = True
has_studied_pattern_wise_dsa = False

if has_studied_prog_lang:
    if has_studied_topic_wise_dsa:
        if has_studied_pattern_wise_dsa:
            print("He knows DSA truly...")
        else:
            print("Knows DSA, Par ratta maarke padha hai...")
    else:
        print("DSA not known")
else:
    print("Very Very Beginner")


#...compound conditions...

age = 20
has_license = True

if age >= 18 and has_license:
    print("Can Drive")

print("Program Completed")


#...Short-circuit Evaluation...

t20 = True
one_day = True
test_cricket = True

if t20 and one_day and test_cricket:
    print("Complete Player")


knows_Python = False
knows_DSA = False
is_premium_member = True

if knows_Python and (knows_DSA or is_premium_member):
    print("Eligible for contest")
else:
    print("Not eligible for contest")

#...Operand Values...
# and & or can return operand values, not just True and False

# and -> return the first Falsy operand if False, return the last operand if all operands are Truthy

# or -> return first truthy operand, return last if all operands are Falsy

# not -> always returns a boolean

print(0 and 100) # 0
print(10 and 1000) # 1000
print(0 or "") # ""
print(0 or 5 or 1000) # 5
print(not "") # True
print(not 0) # True
print(not 100) # False
