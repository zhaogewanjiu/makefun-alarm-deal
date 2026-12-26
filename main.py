"""One line you say to your alarm — make.fun entry."""

import os

LINE = "We had a deal — you scream once, I treat it as a suggestion."
CAP = 160


def write_entry():
    assert len(LINE) == 60, len(LINE)
    assert len(LINE) <= CAP, (len(LINE), CAP)
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    write_entry()
