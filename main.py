"""One-sentence debugging rule: reproduce a flaky failure first, then fix it."""
import os
# The rule itself is the entry: 166 characters, one sentence, no extra output.
RULE = "Reproduce it before you fix it: freeze the seed, clock, and input data until a flaky failure happens every time — a bug you cannot repeat is a bug you will fix twice."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)
if __name__ == "__main__":
    main()
