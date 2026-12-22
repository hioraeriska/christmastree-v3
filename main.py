import os

GRIEVANCE = (
    "You watered me last on the 12th, let Milo sleep in my branches, "
    "and still expect the star straight \u2014 "
)
WARNING = "the needles in your socks were the polite warning; "
ESCALATION = "your slippers get the formal one."
LINE = GRIEVANCE + WARNING + ESCALATION


def check(line):
    assert 1 <= len(line) <= 200, len(line)
    assert line.strip() == line and "\n" not in line
    assert "Milo" in line and "12th" in line
    assert line.endswith("formal one.")
    return line


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
