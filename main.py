import os

LINE = "Restart required to install updates — yes, right now, with 40 unsaved tabs open. No, 'Remind me later' is decorative. Save your work; we're closing everything anyway."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
