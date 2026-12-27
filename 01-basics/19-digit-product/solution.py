"""حاصل‌ضرب رقم‌های عدد سه‌رقمی"""

n = abs(int(input()))
ones = n % 10
tens = (n // 10) % 10
hundreds = n // 100
print(ones * tens * hundreds)
