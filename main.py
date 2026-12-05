# Explain make.fun to a Grandma: a warm, funny one-line explanation for the make.fun competition.
# A village fair is the friendliest frame for a robot contest.
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "Make.fun is a place where clever computer programs compete to do little jobs for prizes, Grandma - like a village fair, except the robots enter the pie contest and the judges are robots too."
LIMIT = 280


def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
