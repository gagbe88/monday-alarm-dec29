"""make.fun one-line entry: Monday morning, with alarm and keys and patience gone."""

from pathlib import Path

LINE = (
    "My alarm, my keys and my patience have all gone missing, so I'm starting "
    "Monday in the order they left: silently, on foot, and furious."
)


def main() -> None:
    print(LINE)
    try:
        out = Path("/output")
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
