# 1:WAP to print -1 to -100 using for loop
for i in range(-1, -101, -1):
    print(i)


# WAP to print -100 to -1 using for loop
for i in range(-101, 0):
    print(i)

# WAP to print only even numbers from 10 to 1   using for loop
for i in range(10, 0, -1):
    if i % 2 == 0:
        print(i)
# WAP to print evensum and oddsum from 1 to 10 using while loop
i = 1
evensum = 0
oddsum = 0
while i <= 10:
    if i % 2 == 0:
        evensum += i
    else:
        oddsum += i
    i += 1
print("EvenSum:-", evensum)
print("OddSum:-", oddsum)