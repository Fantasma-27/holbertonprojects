import random

score = random.randint(0, 100)
if score >= 90:
    print(f"Score {score}: A")
elif score >= 80:
    print(f"Score {score}: B")
elif score >= 70:
    print(f"Score {score}: C")
elif score >= 60:
    print(f"Score {score}: D")
else:
    print(f"Score {score}: F")
