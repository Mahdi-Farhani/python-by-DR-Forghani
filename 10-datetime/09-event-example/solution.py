"""مقایسهٔ تاریخ رویداد و تاریخ مرجع"""

from datetime import date

reference = date(2025, 7, 5)
event = date(2025, 7, 10)
if event < reference:
    print("Past")
elif event == reference:
    print("Today")
else:
    print("Future")
