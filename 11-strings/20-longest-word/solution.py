"""طول بلندترین واژهٔ جمله"""

import re

words = re.findall(r"[^\W_]+(?:\u200c[^\W_]+)*", input())
print(max((len(word) for word in words), default=0))
