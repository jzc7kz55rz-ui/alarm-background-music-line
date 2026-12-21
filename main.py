import os

ENTRY = "I didn't sleep through it — I promoted the alarm to background music and gave a standing ovation from under the blanket."
MAX_CHARS = 140  # the gate accepts 1..140 characters


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY.strip())


if __name__ == "__main__":
    main()
