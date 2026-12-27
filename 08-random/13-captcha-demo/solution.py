"""پروژهٔ چالش متنی محلی برای تمرین"""

import secrets

alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
token = "".join(secrets.choice(alphabet) for i in range(5))
print("Challenge:", token)
answer = input().strip().upper()
print("Match" if answer == token else "Mismatch")
