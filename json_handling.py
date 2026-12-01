import json

student = {
    "name": "Ranjith",
    "age": 18,
    "department": "CSE"
}

with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

with open("student.json", "r") as file:
    data = json.load(file)

print("Student Details:")
print("Name:", data["name"])
print("Age:", data["age"])
print("Department:", data["department"])

print("JSON File Created Successfully")
