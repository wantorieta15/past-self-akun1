import os

ENTRY = (
    "Don't click buy. "
    "That 'dip' is a cliff, not a sale. "
    "Your $2,400 is $37 by Friday, and you still tell people you 'held'."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
