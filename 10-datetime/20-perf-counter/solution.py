"""اندازه‌گیری مدت اجرای حلقه"""

from time import perf_counter

start = perf_counter()
total = 0
for n in range(100_000):
    total += n
elapsed = perf_counter() - start
print(total)
print(f"{elapsed:.6f} seconds")
