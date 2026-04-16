m=int(input("enter marks:"))
if m > 90 and m < 100:
    print("Distinction ")
elif m > 75  and m < 89:
    print("Credit")
elif m > 50 and m < 74:
    print("Pass")
else:
    print("Fail")