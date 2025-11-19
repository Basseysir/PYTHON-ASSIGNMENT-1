# Assignment on creating a Python Dictionary

students = {
    "student1": {"name": "Alice", "age": 20, "grade": "A"},
    "student2": {"name": "Bob", "age": 22, "grade": "B"},
    "student3": {"name": "Charlie", "age": 23, "grade": "C"},
}

#print all students records
for key, record in students.items():
    print(f"{key}: {record}")