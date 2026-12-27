"""برگرداندن علامت عدد"""

def sign(n):
    if n > 0:
        return "Positive"
    if n < 0:
        return "Negative"
    return "Zero"


if __name__ == "__main__":
    print(sign(float(input())))
