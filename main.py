import os

LINE = "v1.4.2: Chair seating bug closed as wontfix; it now stores 6 hoodies, 2 jeans, and a gym bag untouched since March."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
