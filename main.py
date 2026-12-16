import os

LINE = (
    "In 2030, a drone will deliver dinner in 10 minutes; "
    "your family will still need 25 to agree on the pizza toppings."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
