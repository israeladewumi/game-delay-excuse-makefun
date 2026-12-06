from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")


def build_entry():
    opening = "We are delaying launch because the final boss keeps filing HR complaints against playtesters,"
    middle = " and legal says we cannot ship a game"
    punch = " that formally bullies the customer."
    parts = [opening, middle, punch]
    return "".join(parts)


def main():
    entry = build_entry()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
