"""تبدیل نمره به درجهٔ A تا D"""

grade = float(input())
if not 0 <= grade <= 20:
    print("Invalid grade.")
elif grade >= 17:
    print("A")
elif grade >= 14:
    print("B")
elif grade >= 10:
    print("C")
else:
    print("D")
