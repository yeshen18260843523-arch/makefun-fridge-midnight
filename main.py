"""Midnight, bare feet on cold tile, one decisive piece of cheese."""

from pathlib import Path

scene = "At midnight I opened the fridge for a snack"
standoff = "and stood there until the light judged my whole life"
verdict = "then took the cheese anyway."


def midnight_confession() -> str:
    # A tiny courtroom drama: the fridge light prosecutes, appetite wins.
    return f"{scene} {standoff} — {verdict}"


if __name__ == "__main__":
    line = midnight_confession()
    assert len(line) <= 160 and "cheese anyway" in line and line.startswith("At midnight")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8")
    print(line)
