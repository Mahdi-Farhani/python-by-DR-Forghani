"""الگوی مثلث ستاره‌ای"""

for row in range(1, 6):
    for col in range(1, row + 1):
        if col == row:
            print("*")
        else:
            print("*", end=" ")
