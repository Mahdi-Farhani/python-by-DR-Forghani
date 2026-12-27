"""اندازه‌گیری زمان اجرای جمع اعداد ۱ تا یک میلیون"""

import time

start = time.perf_counter()
total = sum(range(1, 1_000_001))
elapsed = time.perf_counter() - start
print(total)
print(f"{elapsed:.6f} seconds")
