"""مجموع اعداد ۱ تا n با تابع"""

def sigma(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


if __name__ == "__main__":
    n = int(input())
    if n < 0:
        print("Enter a non-negative integer.")
    else:
        print(sigma(n))
