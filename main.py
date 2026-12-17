import os

ENTRY = (
    "Formula: [first name]: saw [company]'s [recent launch]; "
    "[peer] cut [pain] [result] in [timeframe]. Want the playbook?\n"
    "Example: Maya: saw Northwind's new checkout; "
    "ShopCo cut cart abandonment 18% in six weeks. Want the playbook?\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
