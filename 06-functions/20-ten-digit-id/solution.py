"""بررسی ده‌رقمی بودن رشتهٔ کد ملی"""

def has_ten_digits(text):
    return len(text) == 10 and text.isdecimal()


if __name__ == "__main__":
    print(has_ten_digits(input().strip()))
