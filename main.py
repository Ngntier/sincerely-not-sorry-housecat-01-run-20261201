import os

LINE = "I apologise for the coffee on your keyboard the way a king apologises for rain: you parked it in my tail's landing zone, so consider the spill a royal blessing."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
assert 1 <= len(LINE) <= 200, len(LINE)
assert LINE.count("\n") == 0
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
