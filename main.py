import os

LINE = "It works on my machine — because mine has the undocumented .env, a database from March, and me at 2:47 a.m. clicking exactly once; our CEO clicked twice."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
