import os

POPUP = (
    "Restart required to install updates — yes, right now, with 40 unsaved "
    "tabs open. No, 'Remind me later' is decorative. Save your work; "
    "we're closing everything anyway."
)


def main():
    """Write the one-line popup where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(POPUP)


if __name__ == "__main__":
    main()
