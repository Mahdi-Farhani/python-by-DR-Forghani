"""معکوس‌کردن رشته و تشخیص پالین‌دروم"""

text = input()
normalized = "".join(char for char in text.casefold() if char.isalnum())
print(f"Reverse: {text[::-1]}")
print(f"Palindrome: {bool(normalized) and normalized == normalized[::-1]}")
