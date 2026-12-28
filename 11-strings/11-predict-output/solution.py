"""بررسی خروجی متدها و دو روش معکوس‌کردن"""

text = "python"
print(text.upper())
print(text.isalpha())
print(text.isdigit())
print(text.capitalize())
print(text.replace("y", "Y"))
print("-".join(text))
print(text[::-1])
print("".join(reversed(text)))
