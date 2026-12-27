"""بزرگ‌ترین رقم با تابع"""

def max_digit(n):
    n = abs(n)
    largest = 0
    while n > 0:
        digit = n % 10
        if digit > largest:
            largest = digit
        n //= 10
    return largest


if __name__ == "__main__":
    print(max_digit(int(input())))
