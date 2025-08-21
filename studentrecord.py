import json

students = [
    {"name": "Ali", "age": 20, "grade": "A"},
    {"name": "Sara", "age": 21, "grade": "B"},
    {"name": "Ahmed", "age": 19, "grade": "A"}
]

with open("students.json", "w") as f:
    json.dump(students, f)

with open("students.json", "r") as f:
    data = json.load(f)

print(data)