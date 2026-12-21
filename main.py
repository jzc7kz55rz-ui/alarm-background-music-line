"""The alarm was not ignored; it was reclassified as music."""

import os

ENTRY = "I didn't sleep through it — I promoted the alarm to background music and gave a standing ovation from under the blanket."
MAX_CHARS = 140


class AlarmExcuse:
    def __init__(self, text, cap):
        self.text = text.strip()
        self.cap = cap

    def validate(self):
        if not self.text or len(self.text) > self.cap:
            raise ValueError("excuse does not fit the morning")
        return self.text


def save(text):
    try:
        os.makedirs("/output", exist_ok=True)
        filename = "/output/entry.txt"
    except OSError:
        filename = "entry.txt"
    with open(filename, "w", encoding="utf-8") as stream:
        stream.write(text)


if __name__ == "__main__":
    # Encore requested; blanket remains seated.
    save(AlarmExcuse(ENTRY, MAX_CHARS).validate())
