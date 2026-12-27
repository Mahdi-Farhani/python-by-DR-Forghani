"""پروژهٔ کرنومتر با تعداد اعشار انتخابی"""

import time

digits = int(input("Decimal digits (0-3): "))
if not 0 <= digits <= 3:
    print("Invalid precision.")
else:
    start = time.perf_counter()
    input("Press Enter to stop: ")
    print(f"{time.perf_counter() - start:.{digits}f} seconds")
