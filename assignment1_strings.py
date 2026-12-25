# Q1
first = input("First name: ")
last = input("Last name: ")
print("Full Name:", first.title(), last.title())

# Q2
sentence = input("Sentence: ")
letters = sentence.replace(" ", "")
print(f"Total: {len(sentence)}, Without spaces: {len(letters)}")

# Q3
text = "Saylani Mass IT Training"
print(text[:7])
print(text[-8:])
print(text[::-1])

# Q4
word = input("Word: ")
count = 0
for letter in word.lower():
    if letter in "aeiou":
        count += 1
print("Vowels:", count)

# Q5
word = input("Word: ")
small = word.lower()
if small == small[::-1]:
    print(word, "is a palindrome")
else:
    print(word, "is not a palindrome")

# Q6
words = input("Sentence: ").split()
longest = ""
for word in words:
    if len(word) > len(longest):
        longest = word
print(f"Words: {len(words)}, Longest: {longest}")

# Q7
msg = " I love Java. Java is great! "
print(msg.strip().replace("Java", "Python"))

# Q8
email = input("Email: ")
at = email.find("@")
if at <= 0 or at == len(email) - 1:
    print("Invalid email")
else:
    print(f"Username: {email[:at]}, Domain: {email[at+1:]}")

# Q9
password = input("Password: ")
upper = False
lower = False
digit = False
for char in password:
    if char.isupper():
        upper = True
    if char.islower():
        lower = True
    if char.isdigit():
        digit = True

if len(password) < 8:
    print("Weak: less than 8 characters")
elif not upper:
    print("Weak: no uppercase letter")
elif not lower:
    print("Weak: no lowercase letter")
elif not digit:
    print("Weak: no digit")
else:
    print("Strong")

# Q10
word = input("Word: ")
seen = ""
results = []
for letter in word:
    if letter not in seen:
        results.append(f"{letter}: {word.count(letter)}")
        seen += letter
print(", ".join(results))
