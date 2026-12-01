import csv

students = [
    ["Name", "Age", "Department"],
    ["Ranjith", 18, "CSE"],
    ["Arun", 19, "CSE"],
    ["Kumar", 18, "IT"]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(students)

with open("students.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)

print("CSV File Created Successfully")
