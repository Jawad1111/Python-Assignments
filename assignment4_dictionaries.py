# Q1
student = {"name": "Ali", "age": 20, "city": "Lahore", "course": "Python"}
for value in student.values():
    print(value)
student["city"] = "Karachi"
student["batch"] = 2
print(student)

# Q2
person = {"name": "Ali", "age": 22}
print(person.get("email", "Not available"))

# Q3
prices = {"apple": 250, "banana": 120, "mango": 300}
for fruit, price in prices.items():
    print(f"{fruit}: Rs. {price}")

# Q4
cart = {"apple": 2, "mango": 3}
total = 0
for fruit, quantity in cart.items():
    total += prices[fruit] * quantity
print("Total: Rs.", total)

# Q5
sentence = input("Sentence: ")
counts = {}
for word in sentence.split():
    counts[word] = counts.get(word, 0) + 1
print(counts)

# Q6
contacts = {}
while True:
    print("1 Add contact, 2 Search contact, 3 Delete contact, 4 Show all, 5 Exit")
    choice = input("Choice: ")
    if choice == "1":
        name = input("Name: ")
        contacts[name] = input("Phone: ")
    elif choice == "2":
        name = input("Name: ")
        print(contacts.get(name, "Contact not found"))
    elif choice == "3":
        name = input("Name: ")
        if name in contacts:
            del contacts[name]
            print("Contact deleted")
        else:
            print("Contact not found")
    elif choice == "4":
        if not contacts:
            print("No contacts")
        for name, phone in contacts.items():
            print(name, phone)
    elif choice == "5":
        break
    else:
        print("Invalid choice")

# Q7
codes = {"PK": "Pakistan", "SA": "Saudi Arabia", "AE": "UAE"}
countries = {}
for code, country in codes.items():
    countries[country] = code
print(countries)

# Q8
term1 = {"Math": 80, "English": 70}
term2 = {"Math": 90, "Science": 85}
combined = term1.copy()
for subject, marks in term2.items():
    combined[subject] = combined.get(subject, 0) + marks
print(combined)

# Q9
students = {
    "Ali": {"Math": 85, "English": 78, "Science": 92},
    "Sara": {"Math": 95, "English": 88, "Science": 90},
    "Usman": {"Math": 55, "English": 70, "Science": 65}
}
highest = -1
below = []
for name, subjects in students.items():
    marks = subjects.values()
    average = sum(marks) / len(marks)
    print(f"{name}: {average:.2f}")
    if average > highest:
        highest = average
        topper = name
    if min(marks) < 60:
        below.append(name)
print("Topper:", topper)
print("Below 60 in a subject:", ", ".join(below))
