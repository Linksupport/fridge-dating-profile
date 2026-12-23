import os

TEXT = (
    "About me: three mustards, a bag of greens in hospice, and a mystery "
    "container I've agreed not to discuss. Seeking a finisher. Green flags: "
    "I only shine when you open me."
)


def write_entry(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


def main():
    out = "/output/entry.txt"
    try:
        write_entry(out)
    except OSError:
        write_entry(os.path.join("output", "entry.txt"))
    print(TEXT)


if __name__ == "__main__":
    main()
