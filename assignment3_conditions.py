# Q1
number = float(input("Number: "))
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")

# Q2
number = int(input("Integer: "))
if number % 2 == 0:
    print("Even")
else:
    print("Odd")

# Q3
a = float(input("First number: "))
b = float(input("Second number: "))
c = float(input("Third number: "))
largest = a
if b > largest:
    largest = b
if c > largest:
    largest = c
print(f"Largest: {largest:g}")

# Q4
marks = float(input("Marks: "))
if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 90:
    print("A+")
elif marks >= 80:
    print("A")
elif marks >= 70:
    print("B")
elif marks >= 60:
    print("C")
elif marks >= 50:
    print("D")
else:
    print("Fail")

# Q5
year = int(input("Year: "))
if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("Leap year")
else:
    print("Not a leap year")

# Q6
username = "admin"
password = "1234"
user = input("Username: ")
pin = input("Password: ")
if user != username:
    print("User not found")
elif pin != password:
    print("Wrong password")
else:
    print("Login successful")

# Q7
units = int(input("Units: "))
if units < 0:
    print("Invalid units")
else:
    if units <= 100:
        bill = units * 10
    elif units <= 200:
        bill = 1000 + (units - 100) * 15
    else:
        bill = 2500 + (units - 200) * 20
    print("Total bill: Rs.", bill)

# Q8
a = float(input("Side 1: "))
b = float(input("Side 2: "))
c = float(input("Side 3: "))
if a+b <= c or a+c <= b or b+c <= a:
    print("Invalid triangle")
elif a == b == c:
    print("Equilateral")
elif a == b or b == c or a == c:
    print("Isosceles")
else:
    print("Scalene")

# Q9
a = float(input("First number: "))
b = float(input("Second number: "))
op = input("Operator: ")
if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op in ("/", "%") and b == 0:
    print("Cannot divide by zero")
elif op == "/":
    print(a / b)
elif op == "%":
    print(a % b)
else:
    print("Invalid operator")
