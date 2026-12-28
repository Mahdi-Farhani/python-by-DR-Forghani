"""شمارش حرف‌ها و نمایش جملهٔ بدون فاصله"""

text = input()
compact = "".join(text.split())
letter_count = sum(char.isalpha() for char in compact)
print(letter_count)
print(compact)
