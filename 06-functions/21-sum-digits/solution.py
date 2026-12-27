"""جمع ارقام با تابع"""

def sum_digits(n):
    n = abs(n)
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total


if __name__ == "__main__":
    print(sum_digits(int(input())))
