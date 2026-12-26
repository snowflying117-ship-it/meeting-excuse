import os

LINE = "Sorry, I wasn't asleep — I was buffering the Q3 synergy deck, and it finally loaded at 'any questions?'"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
