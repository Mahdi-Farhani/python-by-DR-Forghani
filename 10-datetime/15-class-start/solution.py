"""ساخت ساعت شروع کلاس و نمایش HH:MM"""

from datetime import time

try:
    hour = int(input())
    minute = int(input())
    print(time(hour, minute).strftime("%H:%M"))
except ValueError:
    print("Invalid time.")
