"""فاکتوریل بازگشتی"""

def factorial_recursive(n):
    if not 0 <= n <= 200:
        raise ValueError("Enter an integer from 0 to 200.")
    if n == 0:
        return 1
    return n * factorial_recursive(n - 1)


if __name__ == "__main__":
    try:
        print(factorial_recursive(int(input())))
    except ValueError as error:
        print(error)
