from datetime import datetime

now = datetime.now()
print("⌚ समय:", now.strftime("%H:%M:%S"))
print("📅 दिनांक:", now.strftime("%d-%m-%Y"))