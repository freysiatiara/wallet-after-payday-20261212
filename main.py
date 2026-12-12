import os

LINE = (
    "Yesterday I was so full I couldn't close; today rent, a $74 phone bill, "
    "and one 'small' $52 Target run left me holding receipts and a loyalty card."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
