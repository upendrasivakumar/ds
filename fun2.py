# 1. Function to Find the Average of Numbers
def find_average(numbers):
    if len(numbers) == 0:
        return 0
    
    return sum(numbers) / len(numbers)

nums = [10, 20, 30, 40, 50]
print("Average:", find_average(nums))


# 2. Function to Remove Vowels from a String
def remove_vowels(text):
    vowels = "aeiouAEIOU"
    result = ""

    for char in text:
        if char not in vowels:
            result += char

    return result

word = "Programming"
print("Without vowels:", remove_vowels(word))


# 3. Function to Find Maximum Value in a List
def find_max(numbers):
    maximum = numbers[0]

    for num in numbers:
        if num > maximum:
            maximum = num

    return maximum

values = [12, 45, 7, 89, 23]
print("Maximum value:", find_max(values))


# 4. Basic Calculator Function
def calculator(num1, num2, operation):

    if operation == "+":
        return num1 + num2

    elif operation == "-":
        return num1 - num2

    elif operation == "*":
        return num1 * num2

    elif operation == "/":
        if num2 != 0:
            return num1 / num2
        else:
            return "Division by zero is not allowed"

    else:
        return "Invalid operation"

print("Addition:", calculator(10, 5, "+"))
print("Subtraction:", calculator(10, 5, "-"))
print("Multiplication:", calculator(10, 5, "*"))
print("Division:", calculator(10, 5, "/"))


print("Addition:", calculator(10, 5, "+"))
print("Subtraction:", calculator(10, 5, "-"))
print("Multiplication:", calculator(10, 5, "*"))
print("Division:", calculator(10, 5, "/"))


# 5. Function to Find the Longest String in a List
def longest_string(words):
    longest = words[0]

    for word in words:
        if len(word) > len(longest):
            longest = word

    return longest

names = ["Python", "Java", "ArtificialIntelligence", "C"]
print("Longest string:", longest_string(names))


# 6. Additional Problem Using Functions
def rectangle_area(length, width):
    return length * width


def rectangle_perimeter(length, width):
    return 2 * (length + width)

length = 10
width = 5
print("Area of rectangle:", rectangle_area(length, width))
print("Perimeter of rectangle:", rectangle_perimeter(length, width))
