
# Day 4 - Conditional and Loop Exercises
# MathWorks Challenge 61

# Exercise 1: Check Even or Odd

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# Exercise 2: Positive, Negative or Zero

num = int(input("\nEnter a number: "))

if num > 0:
    print("Positive Number")
elif num < 0:
    print("Negative Number")
else:
    print("Zero")


# Exercise 3: Find Largest of Three Numbers

a = 10
b = 25
c = 15

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)


# Exercise 4: Multiplication Table

num = 5

for i in range(1, 11):
    print(num, "x", i, "=", num * i)


# Exercise 5: Sum Using Loop

total = 0

for i in range(1, 6):
    total += i

print("Sum of first five numbers:", total)
