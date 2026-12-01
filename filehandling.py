file = open("student.txt", "w")
file.write("Welcome to Python Programming")
file.close()

file = open("student.txt", "r")
content = file.read()
print("File Content:", content)
file.close()

file = open("student.txt", "a")
file.write("\nLearning Python File Handling")
file.close()

print("File Handling Completed Successfully")
