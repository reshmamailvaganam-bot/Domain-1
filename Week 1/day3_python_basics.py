
# Day 3 - Python Fundamentals
# MathWorks Challenge 61

# 1. Variables and Data Types
student_name = "Student"
age = 18
marks = 85.5
is_completed = True

print("Student Name:", student_name)
print("Age:", age)
print("Marks:", marks)
print("Completed:", is_completed)

# 2. Input and Output
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)

# 3. Basic Data Analysis
data = [80, 75, 90, 85, 70]

total = sum(data)
average = total / len(data)

print("\n--- Data Analysis ---")
print("Dataset:", data)
print("Total:", total)
print("Average:", average)
print("Maximum:", max(data))
print("Minimum:", min(data))
