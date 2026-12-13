import os

LINE = "Bitcoin prints $49,250 on Friday as spot ETF inflows snap a six-week, $7.8 billion outflow streak."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
os.chmod(out_dir, 0o755)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE + "\n")
os.chmod(path, 0o644)
