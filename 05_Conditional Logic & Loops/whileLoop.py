# Loops help us execute the same code multiple times.
# each repetition is called an iteration.
# Python Supports two main loops: while, for.
# A while loop repeats code as long as a condition is True.
# Useful when we don't know the number of iterations in advance.

curr_course = 0
courses_count = 20

print("Placement Series Started!!!")

while curr_course < courses_count:
    print("Keep Studying...")
    print(f"Currently running course {curr_course + 1}")
    curr_course = curr_course + 1

print("Placement Series Completed!!!")

# Controlled Iteration with Counters...

# A counter tracks the number of iterations.
# useful when we want to repeat something a fixed number of times

attempt = 1
max_attempt = 3

while attempt <= 3:
    print(f"Attempting for the {attempt} time")
    attempt = attempt + 1

print("All attempts done")

# ...Processing Input with Sentinel Values...

# A sentinel is a special value used to stop a loop.
# Useful when the number of iterations is unknown.
# Common sentinel values: "stop", "exit", -1.
# The loop continues until the user enters the sentinel.
# A priming read takes input before the loop starts.
# Input is taken again inside the loop to update the condition.

command = input("Enter your command: ")

while command != "stop":
    print(f"Executing command {command}")
    command = input("Enter your command: ")

print("All commands were executed")

