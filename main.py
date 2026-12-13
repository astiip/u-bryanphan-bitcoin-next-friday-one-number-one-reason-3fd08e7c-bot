import os

# Sunday spot sat near 48.5k after a sharp dip and a quick reclaim.
# My call leans on that bounce: higher lows, shorts covering, and the
# round 50k shelf acting like a magnet rather than a wall this week.
LINE = (
    "Bitcoin closes next Friday at $49,720: the V-bounce off $45,649 "
    "keeps printing higher lows, and short covering drags price toward "
    "the $50,000 shelf."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(len(LINE))
