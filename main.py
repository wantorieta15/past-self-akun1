import os


class PastSelfWarning:
    """Builds the one-line warning sent back before the trade."""

    SETUP = "Don't click buy."
    BEAT = "That 'dip' is a cliff, not a sale."
    PUNCH = "Your $2,400 is $37 by Friday, and you still tell people you 'held'."

    def beats(self):
        return [self.SETUP, self.BEAT, self.PUNCH]

    def compose(self):
        return " ".join(self.beats())


class EntryWriter:
    """Writes the composed line to the harness output directory."""

    FILENAME = "entry.txt"

    def __init__(self, text):
        self.text = text

    def output_dir(self):
        return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    def target_path(self):
        return os.path.join(self.output_dir(), self.FILENAME)

    def write(self):
        os.makedirs(self.output_dir(), exist_ok=True)
        path = self.target_path()
        with open(path, "w", encoding="utf-8") as f:
            f.write(self.text)
        os.chmod(path, 0o644)
        return path


def validate(text):
    """Mirror the house gate: 1-280 chars, one line, not only whitespace."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty without surrounding whitespace")
    if len(text) > 280 or "\n" in text:
        raise ValueError("entry must be a single line of at most 280 characters")
    return text


def build_entry():
    return validate(PastSelfWarning().compose())


def main():
    EntryWriter(build_entry()).write()


if __name__ == "__main__":
    main()
