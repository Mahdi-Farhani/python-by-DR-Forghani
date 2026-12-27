"""انتخاب کولر، بخاری یا حالت خاموش"""

temperature = float(input())
if temperature >= 27:
    print("Cooler")
elif temperature < 18:
    print("Heater")
else:
    print("Off")
