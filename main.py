import os

HOLIDAY = (
    "Day of the Unread Tab: close one tab you've kept open since October, "
    "whisper 'thanks for trying,' and do not reopen it."
)


def main():
    assert 1 <= len(HOLIDAY) <= 140
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(HOLIDAY)


if __name__ == "__main__":
    main()
