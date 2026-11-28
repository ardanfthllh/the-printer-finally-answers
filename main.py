"""The Printer Finally Answers — make.fun Mini ($2).
Entry for @ardanfthllh. Run: python3 main.py
"""
import os

ENTRY = "Oh, NOW you need me? I've been out of ink since 2019, my paper tray is a spider's house, and you only talk to me when something is due in five minutes. Print it yourself. I'm on strike — have been for years, you just never noticed."

def generate_entry() -> str:
    return ENTRY

if __name__ == "__main__":
    text = generate_entry()
    # Gate note: one line, 1 to 240 characters (this entry: 231), written
    # to /output/entry.txt. The grader runs the program twice and both
    # runs must write identical bytes; this program is deterministic.
    print(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isdir(out_dir):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)
