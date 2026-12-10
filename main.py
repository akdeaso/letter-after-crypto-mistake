import os

ENTRY = """Hey,

$412, gone at 1:40 a.m. because you pasted your seed phrase into a chat calling itself "support." I know that drop in your stomach; I have stared at a balance of $3.17 for the same reason.

The one lesson worth keeping: nobody helping you will ever need the words that own your money. Anyone who asks is not support, whatever their logo says.

Tonight, move what is left to a fresh wallet, write the new phrase on paper, and wait seven days before buying anything over $20. I will stay on the call while you do it; coffee is on me.

You did not prove you are careless. You proved you were tired, and someone was waiting for exactly that. We fix the setup, then keep going.

— me"""
MAX_CHARS = 700


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if any((ord(ch) < 32 and ch not in "\n") or ord(ch) == 127 for ch in text):
        raise ValueError("entry contains control characters")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds 700 characters")


def main():
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
