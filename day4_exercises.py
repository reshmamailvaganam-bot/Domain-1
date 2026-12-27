# 1. Even or Odd
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# 2. Positive or Negative
num = int(input("Enter a number: "))

if num > 0:
    print("Positive Number")
elif num < 0:
    print("Negative Number")
else:
    print("Zero")


# 3. Largest of three numbers
a = 10
b = 25
c = 15

if a > b and a > c:
    print("Largest:", a)
elif b > c:
    print("Largest:", b)
else:
    print("Largest:", c)


# 4. Multiplication table
for i in range(1, 11):
    print("5 x", i, "=", 5 * i)


# 5. Sum using loop
total = 0

for i in range(1, 6):
    total = total + i

print("Sum of first five numbers:", total)