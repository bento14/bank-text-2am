"""2 A.M. Bank Text: One Liner (make.fun) — v2 upgrade.

Writes the single-line bank text to /output/entry.txt.
Gate: UTF-8 text, 1-179 characters, not only white space.

v1 ("Passive Income Secrets... Active balance: $17.42. The secret
was me.") fell 507/3372 -> 595/4399: neat wordplay, but the punch
needs a beat to decode and the account's voice arrives only in the
last word. v2 was chosen from 25 fresh candidates (copywriter:
winners hide in 15-25) with a criterion-sliced head-to-head gate
(eval-frameworks; internal simulation): bank-text/account voice,
first-read punch, specificity, surprise, voice+length. The winner
makes the account a character throughout — a spurned partner who
would have gone to the couples' class for free.
"""

import os

# Second editing pass (thinking_revised), 5-pass edit read aloud:
# bank register kept in the amounts ($175.00 / $29.16), "For one."
# is the first-read punch, and the closer contracts to "would've"
# because a hurt partner texts in contractions, not statements.
# 102 characters, one line, under the 180 cap.
LINE = (
    "2:03 AM: $175.00, couples' pottery class. For one. "
    "Balance: $29.16. I would've gone with you for free."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
