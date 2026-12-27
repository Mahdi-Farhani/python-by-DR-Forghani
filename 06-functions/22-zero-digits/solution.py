"""تعداد رقم صفر با تابع"""

def count_zero_digits(n):
    n = abs(n)
    if n == 0:
        return 1
    count = 0
    while n > 0:
        if n % 10 == 0:
            count += 1
        n //= 10
    return count


if __name__ == "__main__":
    print(count_zero_digits(int(input())))
