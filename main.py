import os

LINE = "Exceeds Expectations: set one goal ('make money'), delegated everything, and manages me entirely via 'done yet?'"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
