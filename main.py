import os

ENTRY = (
    "'We're family' until you denied my 2 PTO days for Dad's surgery "
    "and swapped our bonus for a $9 pizza \u2014 my real family brought "
    "food to the hospital, not instead of a paycheck."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
