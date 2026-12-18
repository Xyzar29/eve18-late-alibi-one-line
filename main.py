import os

LINE = (
    "LateAlibi turns one tap into a boss-proof excuse: "
    "'My cat sat on my keys and negotiated from strength.' "
    "Sincere, absurd, or HR-safe tones. Download free."
)


def main():
    path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
