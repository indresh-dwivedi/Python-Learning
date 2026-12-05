# The break statement...

search_num = 5

for num in range(1, 11):
    if num == search_num:
        print(f"Number found: {search_num}")
        break
    print(f"Checked number {num}")

print("Program Completed")

# The continue statement...

for course in range(1, 11):
    if course == 7:
        print(f"Not learning the course: {course}")
        continue
    print(f"Studying course: {course}")

print("All courses Completed")

# ...The loop else clause...

# is_found = False

# for num in range(1, 6):
#     if num == 7:
#         is_found = True
#         print("Element Found")
#         break

# # run some code when element is not found
# if not is_found:
#     print("Element not found")

# print("Program completed")

for num in range(1, 6):
    if num == 7:
        print("Element Found")
        break
else:
    print("Element not found")

print("Program completed")
