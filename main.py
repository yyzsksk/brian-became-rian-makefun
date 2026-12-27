from pathlib import Path

LINE = (
    "You hid Brian's birthday cake in me, ate the B off his name at 12:40, "
    "then asked if turning him into 'rian' counted as sharing."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
