# Q1
fruits = ["pear", "orange", "banana", "grape", "kiwi"]
print(fruits[0], fruits[-1])
fruits.append("mango")
fruits.insert(1, "apple")
print(fruits)
print("Length:", len(fruits))

# Q2
marks = [78, 85, 62, 90, 71]
total = sum(marks)
average = total / len(marks)
print(f"Total: {total}, Average: {average:.2f}, Highest: {max(marks)}, Lowest: {min(marks)}")

# Q3
nums = [12, 7, 33, 40, 18, 5, 21]
even = []
odd = []
for num in nums:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)
print("Even:", even)
print("Odd:", odd)

# Q4
numbers = [1, 2, 3, 4, 5]
backwards = []
for number in numbers:
    backwards.insert(0, number)
print(backwards)

# Q5
items = [3, 5, 3, 8, 5, 9, 1, 8]
unique = []
for item in items:
    if item not in unique:
        unique.append(item)
print(unique)

# Q6
numbers = [45, 12, 89, 67, 89, 23]
largest = max(numbers)
while largest in numbers:
    numbers.remove(largest)
print("Second largest:", max(numbers))

# Q7
shopping = []
while True:
    item = input("Item or done: ").strip()
    if item.lower() == "done":
        break
    if item:
        shopping.append(item)
for i in range(len(shopping)):
    print(f"{i+1}. {shopping[i]}")

# Q8
a = [1, 2, 3, 4, 5]
b = [4, 5, 6, 7]
common = []
for number in a:
    if number in b:
        common.append(number)
print(common)

# Q9
names = ["ali", "sara", "ahmed"]
print([n*n for n in range(1, 11)])
print([n for n in range(1, 51) if n % 7 == 0])
print([name.upper() for name in names])

# Q10
students = [["Ali", 85], ["Sara", 92], ["Usman", 78], ["Ayesha", 95]]
total = 0
highest = -1
for name, marks in students:
    print(name, marks)
    total += marks
    if marks > highest:
        highest = marks
        topper = name
print(f"Topper: {topper} ({highest})")
print("Class average:", total / len(students))
