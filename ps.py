# 1. Remove Duplicates from Given List
a = [2, 3, 4, 2, 3, 4, 5, 7]

result = []

for i in a:
    if i not in result:
        result.append(i)

print(result)

# 2. Print Numbers Which Form a Prime Number After Adding 1
def is_prime(n):

    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


arr = [7, 4, 7, 23, 10, 6]

for num in arr:
    if is_prime(num + 1):
        print(num, end=" ")

# 3. Count Characters in String
a = "aaabbaaccdd"

result = ""
visited = ""

for char in a:

    if char not in visited:
        count = a.count(char)
        result += char + str(count)
        visited += char

print(result)