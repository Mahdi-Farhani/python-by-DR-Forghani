"""جدا کردن بخش اعشاری"""

from decimal import Decimal


def fractional_part(n):
    return n - int(n)


if __name__ == "__main__":
    print(fractional_part(Decimal(input())))
