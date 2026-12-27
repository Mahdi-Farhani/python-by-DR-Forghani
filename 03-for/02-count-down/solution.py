"""نمایش نزولی ۲۰ تا ۱ در یک سطر"""

for n in range(20, 0, -1):
    if n == 1:
        print(n)
    else:
        print(n, end=" ")
