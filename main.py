from pathlib import Path

# Pillow's alibi contingency, courtroom cluster kept but new
# evidence: the alarm did it, the pillow was just soft landing,
# and the snooze button has already confessed nine times.
LINE = (
    "Your Honor, he set the alarm. I merely provided the snooze "
    "button with a soft place to land."
)


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError("line must be 1 to 120 characters")
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("one trimmed line")
    if "alarm" not in LINE or "snooze" not in LINE:
        raise ValueError("the alarm is the alibi")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
