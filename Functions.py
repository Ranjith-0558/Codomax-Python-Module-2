def greet(name):
    print("Hello", name)

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Cannot divide by zero"

greet("Ranjith")

print("Addition:", add(10, 20))
print("Subtraction:", subtract(20, 10))
print("Multiplication:", multiply(5, 4))
print("Division:", divide(20, 5))
