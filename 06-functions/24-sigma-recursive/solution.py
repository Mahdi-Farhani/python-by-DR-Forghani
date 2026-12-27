"""سیگمای بازگشتی"""

def sigma_recursive(n):
    if not 0 <= n <= 200:
        raise ValueError("Enter an integer from 0 to 200.")
    if n == 0:
        return 0
    return n + sigma_recursive(n - 1)


if __name__ == "__main__":
    try:
        print(sigma_recursive(int(input())))
    except ValueError as error:
        print(error)
