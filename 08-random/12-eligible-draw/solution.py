"""پروژهٔ انتخاب از فهرست حساب‌های فرضی واجد شرایط"""

import random
import sys

eligible = []
for line in sys.stdin:
    account = line.strip()
    if not account:
        break
    if account not in eligible:
        eligible.append(account)
if eligible:
    print("Winner:", random.choice(eligible))
else:
    print("No eligible account.")
