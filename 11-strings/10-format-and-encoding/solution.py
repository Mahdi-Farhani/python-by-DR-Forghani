"""قالب‌بندی رشته و تبدیل میان متن و بایت"""

text = "hELLO wORLD"
print(text.capitalize())
print(text.title())
print("Hello World".swapcase())
print("Hi".center(6, "*"))
print("Hi".ljust(6, "."))
print("Hi".rjust(6, "."))
print("42".zfill(4))
encoded = "سلام".encode("utf-8")
print(encoded.decode("utf-8"))
print("سلام".isalpha())
