# 1. Print a Greeting
print("Hello, Cedrick")


# 2. Variables and Output
name = "Cedric"
age = 19
country = "Kenya"

print("My name is", name, ", I am", age, "years old, and I live in", country)


# 3. Basic Arithmetic
a = 10
b = 5

print("Sum:", a + b)
print("Difference:", a - b)
print("Product:", a * b)
print("Division:", a / b)


# 4. Even or Odd Checker
number = 8

if number % 2 == 0:
    print(number, "is even")
else:
    print(number, "is odd")


# 5. Simple Calculator
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)
print("Division:", num1 / num2)


# 6. List Operations
fruits = ["apple", "banana", "orange", "mango", "grape"]

print("Fruits list:", fruits)
print("First fruit:", fruits[0])
print("Last fruit:", fruits[-1])

fruits.append("pineapple")
print("After adding fruit:", fruits)

fruits.remove("banana")
print("After removing fruit:", fruits)


# 7. Loop Through Numbers
for i in range(1, 11):
    print(i)


# 8. Sum of Numbers from 1 to 20
total = 0
for i in range(1, 21):
    total += i

print("The sum is:", total)


# 9. Multiplication Table of 5
for i in range(1, 11):
    print("5 x", i, "=", 5 * i)


# 10. Function: Square of a Number
def square(num):
    return num * num

print("Square of 4:", square(4))


# 11. Count Vowels
word = input("Enter a word: ")
vowels = "aeiou"
count = 0

for letter in word.lower():
    if letter in vowels:
        count += 1

print("Number of vowels:", count)


# 12. Dictionary Practice
student = {
    "name": "Cedrick",
    "age": 19,
    "course": "Python"
}

for key, value in student.items():
    print(key, ":", value)


# 13. Find the Largest Number
numbers = [4, 7, 1, 9, 3]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest number:", largest)


# 14. Password Checker
password = input("Enter a password: ")

if len(password) >= 8:
    print("Password is strong")
else:
    print("Password is too short")


# 15. Number Guessing Game
secret_number = 7
guess = int(input("Guess the number: "))

if guess > secret_number:
    print("Too high")
elif guess < secret_number:
    print("Too low")
else:
    print("Correct!")


# Optional Challenge: FizzBuzz
for i in range(1, 51):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)