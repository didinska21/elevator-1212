import os

TEXT = "Someone brought fish soup in a paper bag, so we are pausing between floors until it learns consequences."


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT and "\r" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
