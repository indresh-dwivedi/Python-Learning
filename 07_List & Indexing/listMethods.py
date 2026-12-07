#...Adding Items to a list...

# (i) append() 
#  -  Adds one element at the end
#  -  Increases the list length by 1
#  -  Can also add a list as a single element

# (ii) insert()
#  - Adds an element at a given index
#  - Existing elements shift to the right
#  - Syntax: list.insert(index, value)

nums = [10, 20, 30, 40]
# print(nums)
nums.append(50)
# print(nums)

nums2 = [60, 70]
nums.append(nums2)
# print(nums)

numbers = [10, 20, 40]
numbers.insert(2, 30)
# print(numbers)


#...Merging Lists...
# (i) extend()
#  - Adds each element from an iterable to the end.
#  - Unlike append(), it does not add the entire iterable as one element.
#  - Modifies the original list.

numbers1 = [1, 2, 3]
numbers2 = [[4, 5], 6]

numbers1.extend(numbers2)
# print(numbers1)


#...Removing Items...

# (i) remove(value)
#  - Removes the first matching element.
#  - Raises ValueError if the value is missing.

# (ii) pop(index)
#  - Removes an element by index.
#  - Returns the removed element.
#  - Without an index, removes the last element.
#  - Invalid indices raise IndexError.

# (iii) clear()
#  - Removes all elements.
#  - Leaves an empty list.

# nums = [10, 20, 30, 40, 20]

# nums.remove(20)
# print(nums)

numbers = [10, 20, 30, 40, 50]

# x = numbers.pop(2)
# print(x)
# print(numbers)

# y = numbers.pop()
# print(y)
# print(numbers)

# print(id(numbers))
# numbers.clear()
# print(id(numbers))


#...Organising data...

# (i) sort()
#  - Sorts elements in ascending order by default.
#  - Use reverse=True for descending order.
#  - Changes the original list.

# (ii) reverse()
#  - Reverses the current order.
#  - Does not sort the elements.

# Note -> Both sort() and reverse() modify the original list and return None.

# Use sorted(nums) gives a new sorted list.

numbers = [10, 30, 90, 60, 20, 15]
# print(numbers)
# numbers.sort()
# print(numbers)
# numbers.sort(reverse=True)
# print(numbers)

# numbers.reverse()
# print(numbers)

# l = sorted(numbers)
# print(l)
# print(numbers)


#...Locating Data...

# (i) index(value)
#  - Returns the index of the first matching element.
#  - Raises ValueError if not found.

# (ii) count(value)
#  - Counts how many times a value appear.
#  - Returns 0 if the value is missing.

nums = [10, 20, 30, 40, 20]
print(nums.index(20))
print(nums.count(20))
