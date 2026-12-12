import os

TEXT = "★★☆☆☆ Floors: excellent for naps. Human reheats fish, locks cheese in the loud cold box, and said 'walk?' at 9:47pm then sat down; his socks taste like home, so I'll stay."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as entry:
    entry.write(TEXT)
