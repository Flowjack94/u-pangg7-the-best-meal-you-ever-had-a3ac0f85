import os

ENTRY = "The best meal I ever had was instant noodles at 3 a.m., eaten standing over the sink, salt packet #2, while the deploy I broke at midnight was still on fire — ticket #4821."

MAX_CHARS = 200


def main():
    text = ENTRY.strip()
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if "\n" in text or not text.endswith("."):
        raise ValueError("entry must be a single line ending with a period")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
