def add(a, b):
    return a + b

print(add(10, 5))
print(add("10", "5"))

# Adding Type Hints

def calculate_total(price: float, quantity: int) -> float:
    return price * quantity

print(calculate_total(18.0, 3))

# Type Hints for collections

def print_students(students: list[str]) -> None:
    for s in students:
        print(s.upper())

name  = ["indresh", "anshika", "pari", "raghav"]

print_students(name)

# Handling multiple types (Union)

def find_elements(students: list[str], name: str) -> int | None:
    if name in students:
        return students.index(name)
    return None

name1 = ["indresh", "isha", "anshika"]
res = find_elements(name1, "anshika")
print(res)


# Documenting Functions with Docstrings...

def calculate_area(length: float, width: float) -> float:
    """
       Calculates the area of a rectangle

       Args:
           length: Length of the rectangle
           width: Width of the rectangle
        
        Returns:
            Returns the area of the rectangle
    """
    return length * width

print(calculate_area(10, 20))
