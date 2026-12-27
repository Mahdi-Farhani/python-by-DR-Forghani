"""نمایش متن در رنگ‌های تصادفی ترمینال"""

import random

for i in range(10):
    color = random.randint(30, 37)
    print(f"\033[{color}mColorful message!\033[0m")
