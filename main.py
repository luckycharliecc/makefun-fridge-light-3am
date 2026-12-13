"""Entry program: the fridge light speaks at 3 a.m., for make.fun."""
from pathlib import Path

LINE = (
    "3 a.m. — that's the last cold chicken leg, 'just checking it's "
    "still good,' and at breakfast Qiuqiu, 3.5 kg, takes the blame "
    "for a shelf she cannot reach."
)


def get_line():
    if not 1 <= len(LINE) <= 160:
        raise ValueError("line must be 1-160 characters")
    return LINE


def main():
    text = get_line()
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
