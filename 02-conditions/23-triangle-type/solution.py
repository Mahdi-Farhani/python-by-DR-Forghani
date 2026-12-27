"""تشخیص نوع مثلث و اعتبار ضلع‌ها"""

a = float(input())
b = float(input())
c = float(input())
if a <= 0 or b <= 0 or c <= 0 or a + b <= c or a + c <= b or b + c <= a:
    print("Invalid triangle")
elif a == b == c:
    print("Equilateral")
elif a == b or a == c or b == c:
    print("Isosceles")
else:
    print("Scalene")
