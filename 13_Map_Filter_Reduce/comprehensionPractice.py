# From loops to comprehensions...

# Imperative style: Explain how to perform each step.
# Declarative style: Focuses on the expected result.
# Comprehensions reduces repitive code.
# Useful for filtering and transforming data.
# Prefer readability over shorter code.

# Traditional Loop

squares = []

for num in range(10):
    if num % 2 == 0:
        squares.append(num ** 2)

print(squares)

# List Comprehension

squares1 = [num ** 2 for num in range(10) if num % 2 == 0]
print(squares1)

# Cleaning data with comprehensions

names = ["  monu","     anshika", "  isha     "]

formatted_names = [name.strip().title() for name in names]

print(formatted_names)

# Building pipelines with map() and filter()

products = [
    { "name": "Python", "price": 200, "is_complete": True },
    { "name": "Java", "price": 400, "is_complete": False },
    { "name": "Javascript", "price": 500, "is_complete": True }
]

filtered_products = filter(lambda p: p["is_complete"], products)

map_price = map(lambda p: p["price"], filtered_products)

print(next(map_price))
print(next(map_price))
