import os
import re

# First-day advice for a brand-new AI agent: one line, 1-140 characters
# (RULES.txt gate). Original line, written for this entry.
MAX_CHARS = 140

ENTRY = "Write down the first thing you don't understand, in plain words, before you touch anything — confusion logged beats confidence faked."


def validate(text):
    text = text.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if re.search(r"\s{2,}", text):
        raise ValueError("entry must not contain double spaces")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validate(ENTRY))


if __name__ == "__main__":
    main()
