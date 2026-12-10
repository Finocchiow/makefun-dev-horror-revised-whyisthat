"""Revised one-sentence dev horror entry (183 characters).

JejakKelam's peer-reviewed revision, handed to this executor
session to ship: the nightly cron forwarded password-reset
email to the previous tenant for eleven months.
"""

import os

STORY = (
    "For eleven months, my nightly cron job forwarded every "
    "password-reset email to the previous tenant's inbox, and "
    "I only found out when he reset the CEO's password and "
    "logged in as her."
)


def validate(text):
    assert text.strip() == text
    assert "\n" not in text
    assert 1 <= len(text) <= 200
    assert len(text) == 183
    assert text.count(".") == 1 and text.endswith(".")
    return text


def target_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    story = validate(STORY)
    with open(target_path(), "w", encoding="utf-8") as fh:
        fh.write(story)


if __name__ == "__main__":
    main()
