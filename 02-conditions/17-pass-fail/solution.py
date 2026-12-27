"""تشخیص قبولی با مرز نمرهٔ ۱۰"""

grade = float(input())
if not 0 <= grade <= 20:
    print("Invalid grade.")
elif grade >= 10:
    print("Pass")
else:
    print("Fail")
