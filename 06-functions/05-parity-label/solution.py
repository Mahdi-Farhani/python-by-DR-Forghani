"""برگرداندن عبارت زوج یا فرد"""

def parity(n):
    if n % 2 == 0:
        return "Even"
    return "Odd"


if __name__ == "__main__":
    print(parity(int(input())))
