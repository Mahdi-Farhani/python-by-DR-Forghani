"""جست‌وجوی خطی عدد"""

values = [8, 3, 14, 6, 11]
target = 6
for index, value in enumerate(values):
    if value == target:
        print(f"Found at index {index}")
        break
else:
    print("Not found")
