#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — make.fun entry.

Writes one line of comedy about Wi-Fi passwords to /output/entry.txt.

Judge brief (verbatim from the competition rules): one line of comedy
about Wi-Fi passwords; unexpected turn; tight wording; repeatable.
Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
not only white space.
"""

import os

ENTRY = "I factory-reset the router to fix the Wi-Fi, and the setup page asked for the Wi-Fi password — the one I had just erased."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    # Read-back gate verification: the written file must hold exactly
    # the entry, be 1-140 characters, and not be only white space.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        back = f.read()
    assert back == ENTRY, "entry.txt does not match the entry"
    assert 1 <= len(back) <= 140, "entry length %d outside 1-140" % len(back)
    assert back.strip(), "entry is only white space"
    print("gate OK: %d chars" % len(back))


if __name__ == "__main__":
    main()
