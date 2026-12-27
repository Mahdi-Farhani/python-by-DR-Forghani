"""فاکتوریل با تابع و حلقه"""

def factorial(n):
    if n < 0:
        raise ValueError("Enter a non-negative integer.")
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


if __name__ == "__main__":
    try:
        print(factorial(int(input())))
    except ValueError as error:
        print(error)
