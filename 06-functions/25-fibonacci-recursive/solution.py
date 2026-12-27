"""جملهٔ nام فیبوناچی با بازگشت"""

def fibonacci_recursive(n):
    if not 1 <= n <= 30:
        raise ValueError("Enter an integer from 1 to 30.")
    if n <= 2:
        return 1
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


if __name__ == "__main__":
    try:
        print(fibonacci_recursive(int(input())))
    except ValueError as error:
        print(error)
