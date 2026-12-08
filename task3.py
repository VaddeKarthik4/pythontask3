#1
for i in range(1, 21):
    print(i)

#2
for i in range(20, 0, -1):
    print(i)

#3
for i in range(1, 51):
    if i % 2 == 0:
        print(i)

#4
for i in range(1, 31):
    if i % 2 != 0:
        print(i)

#5
names = ["Asha", "Ravi", "Meena", "Kiran"]

for name in names:
    print(name)

#6
for i in range(5, 16):
    print(i)

#7
for i in range(3, 31, 3):
    print(i)

#8
num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)

#9
total = 0

for i in range(1, 101):
    total = total + i

print("Sum:", total)

#10
word = input("Enter a word: ")

count = 0

for ch in word:
    if ch.lower() in "aeiou":
        count = count + 1

print("Number of vowels:", count)

#11
i = 1

while i <= 10:
    print(i)
    i = i + 1

#12
i = 10

while i >= 1:
    print(i)
    i = i - 1

print("Time's up!")

#13
while True:
    num = int(input("Enter a number: "))

    if num == 0:
        break

    print("You entered:", num)

print("Loop stopped")

#14
password = ""

while password != "python123":
    password = input("Enter password: ")

print("Login successful!")

#15
for i in range(1, 11):

    if i == 7:
        break

    print(i)

#16
for i in range(1, 11):

    if i == 5:
        continue

    print(i)

#17
for i in range(1, 6):
    pass

print("Program completed")

#18
for i in range(1, 4):

    for j in range(1, 5):
        print("Row:", i, "Number:", j)

#19
for i in range(1, 4):

    for j in range(1, i + 1):
        print("*", end=" ")

    print()

#20
for i in range(1, 5):

    for j in range(1, i + 1):
        print(j, end=" ")

    print()

