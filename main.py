import os

LINE = "You kept the curtain closed so the sofa wouldn't fade. I went yellow instead."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
