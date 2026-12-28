"""تبدیل حروف بزرگ انگلیسی به حروف کوچک"""

import string

text = input()
translation = str.maketrans(string.ascii_uppercase, string.ascii_lowercase)
print(text.translate(translation))
