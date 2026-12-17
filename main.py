import os

TEXT = "Just one more: a 3 kB helper to check if a number is odd, plus its 400 transitive cousins who apparently all need jobs."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
