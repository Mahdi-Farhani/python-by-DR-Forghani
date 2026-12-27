"""محاسبهٔ قیمت با تخفیف ۱۵ درصد"""

def apply_discount(price, percent):
    return price - price * percent / 100


if __name__ == "__main__":
    print(f"{apply_discount(float(input()), 15):.2f}")
