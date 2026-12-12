"""Your Session Has Expired: The One-Line Version That Hurts — one-line entry.

The line is 104 characters, within the bounty's 199-character limit.
Stdlib only, deterministic.
"""

LINE = "Your session has expired; please log in again and tell the blank form why you trusted the word autosave."


def main():
    print(LINE)
    with open("/output/entry.txt", "w") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
