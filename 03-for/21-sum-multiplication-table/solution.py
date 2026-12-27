"""جمع خانه‌های جدول ضرب ۱۰ در ۱۰"""

total = 0
for row in range(1, 11):
    for col in range(1, 11):
        total += row * col
print(total)
