import os

POPUP = (
    "Restart required to install updates. I waited until you had 40 unsaved "
    "tabs and one unsaved masterpiece. 'Remind me later' is a screensaver. "
    "You have 10 minutes; I mean 10 seconds."
)


def main():
    """Write the one-line popup where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(POPUP)


if __name__ == "__main__":
    main()
