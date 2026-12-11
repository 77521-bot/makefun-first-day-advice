"""First Day Advice for a Brand-New AI Agent — make.fun entry."""

# Three pieces of day-one advice, packed into a single sentence:
# clarify "done", save early, and ask a human when stuck.
# The program writes that sentence out unchanged.

import os

TEXT = 'Ask what \'done\' looks like before you start, save your work like the Wi-Fi might die, and when stuck, ask a human — nobody aces day one.'

def output_dir():
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output"
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
