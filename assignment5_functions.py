# Q1
def greet(name, city="Islamabad"):
    return f"Hello {name} from {city}!"

# Q2
def rectangle_area(length, width):
    return length * width

def circle_area(radius):
    return round(3.14159265 * radius * radius, 2)

# Q3
def is_prime(n):
    if n < 2:
        return False
    for divisor in range(2, n):
        if n % divisor == 0:
            return False
    return True

# Q4
def get_stats(numbers):
    average = sum(numbers) / len(numbers)
    return min(numbers), max(numbers), average

# Q5
def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9

def convert(value, unit):
    if unit == "C":
        return celsius_to_fahrenheit(value)
    if unit == "F":
        return fahrenheit_to_celsius(value)
    return "Invalid unit"

# Q6
def count_vowels(text):
    count = 0
    for letter in text.lower():
        if letter in "aeiou":
            count += 1
    return count

def reverse_words(sentence):
    words = sentence.split()
    return " ".join(words[::-1])

# Q7
def calculate_grade(marks):
    if marks < 0 or marks > 100:
        return "Invalid marks"
    if marks >= 90:
        return "A+"
    if marks >= 80:
        return "A"
    if marks >= 70:
        return "B"
    if marks >= 60:
        return "C"
    if marks >= 50:
        return "D"
    return "Fail"

def report(students):
    passed = 0
    for name, marks in students.items():
        print(name, marks, calculate_grade(marks))
        if 50 <= marks <= 100:
            passed += 1
    print("Passed:", passed)

if __name__ == "__main__":
    print(greet("Ali"))
    print(greet("Sara", "Karachi"))
    print(rectangle_area(8, 5))
    print(circle_area(7))
    for n in range(1, 51):
        if is_prime(n):
            print(n, end=" ")
    print()
    low, high, average = get_stats([10, 20, 30, 40])
    print((low, high, average))
    print(convert(100, "C"))
    print(convert(32, "F"))
    print(count_vowels("Education"))
    print(reverse_words("I love Python"))
    report({"Ali": 85, "Sara": 92, "Usman": 45})
