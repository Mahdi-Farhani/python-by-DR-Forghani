"""ساخت جدول ضرب n×n"""

try:
    size = int(input())
    if size <= 0:
        raise ValueError
except ValueError:
    print("Enter a positive integer.")
else:
    width = len(str(size * size))
    for row in range(1, size + 1):
        print(" ".join(f"{row * column:>{width}}" for column in range(1, size + 1)))
