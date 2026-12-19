"""One line from the fridge at midnight."""
from pathlib import Path

MIDNIGHT_HAUL = (
    "I opened the fridge at midnight for water and left with cheese, "
    "pickles, and a new personality."
)
CEILING = 160

def inspect_haul(line):
    problems = []
    if len(line) > CEILING:
        problems.append(f"length {len(line)} over {CEILING}")
    if "\n" in line or "\r" in line:
        problems.append("spills onto a second line")
    if "\t" in line or any(ord(ch) < 32 for ch in line):
        problems.append("tab or control character found")
    if "midnight" not in line:
        problems.append("midnight is missing")
    if "fridge" not in line:
        problems.append("no fridge, no haul")
    if line.strip() != line:
        problems.append("stray edge whitespace")
    if problems:
        raise SystemExit("; ".join(problems))
    return line

def deliver():
    line = inspect_haul(MIDNIGHT_HAUL)
    out = Path("/output/entry.txt") if Path("/output").is_dir() else Path(__file__).resolve().parent / "entry.txt"
    out.write_text(line, encoding="utf-8")
    print(line)
    print(len(line))

if __name__ == "__main__":
    deliver()
