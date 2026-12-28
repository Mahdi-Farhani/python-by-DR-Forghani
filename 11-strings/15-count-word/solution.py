"""شمارش تکرار یک واژه در متن"""

import re

text = input().casefold()
target = input().strip().casefold()
pattern = r"[^\W_]+(?:\u200c[^\W_]+)*"
words = re.findall(pattern, text)
print(words.count(target))
