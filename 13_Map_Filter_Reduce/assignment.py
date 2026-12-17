# Software Engineering Course Enrollment..
from functools import reduce

enrollments = [
    "101,Python,completed,999",
    "102,DSA,pending,1999",
    "103,System Design,completed,2999",
    "104,AI Engineering,failed,3999",
    "105,Python,completed,999",
    "106,DSA,completed,1999"
]

def convert_enrolment_to_obj(enrolment):
    id_course, course, status, price = enrolment.split(",") # [101, Python, completed, 999]

    return {
        "id": id_course,
        "course": course,
        "status": status,
        "price": float(price)
    }

# Convert strings into dictionaries (Extract & Parse)
l = [convert_enrolment_to_obj(enrolment) for enrolment in enrollments]

# Transform: Keep completed transactions (filter())
completed_courses = filter(lambda p: p["status"] == "completed", l)

# Aggregate (reduce() - calculate total revenue)
revenue = reduce(lambda a, b: a + b["price"], completed_courses, 0)

# Print("Software Engineering Total Revenue: ", revenue)
print("Software Engineering Total Revenue: ", revenue)
