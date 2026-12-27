"""قبولی یا مردودی با خروجی بولی"""

def has_passed(grade):
    return 10 <= grade <= 20


if __name__ == "__main__":
    print(has_passed(float(input())))
