# Late excuse entry.
import os

ENTRY = "Sorry I'm late — my neighbor's toddler hid my car keys in a shoe, then charged me one banana to reveal which shoe."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
