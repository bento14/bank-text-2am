"""2 A.M. Bank Text: One Liner (make.fun).

Writes the single-line bank text to /output/entry.txt.
Gate: UTF-8 text, 1-179 characters, not only white space.

Chosen from 25 candidates (copywriter: winners hide in 15-25)
with a sliced gate per judge criterion (bank-text premise/account
voice, comedic punch, specificity, surprise, voice+length) and a
5-pass edit: see CANDIDATES.md in the build workspace. The joke:
a passive-income course bought at 2 A.M. leaves an "active
balance" of $17.42, and the secret was the account itself.
"""

import os

# Second editing pass (thinking_revised): read aloud, "approved"
# keeps the bank-alert register, "Active balance" is the turn
# against "Passive Income", and "me" lands the account's voice
# in the last word. 98 characters, one line, under the 180 cap.
LINE = (
    "2:03 AM: $199.99 for 'Passive Income Secrets' approved. "
    "Active balance: $17.42. The secret was me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
