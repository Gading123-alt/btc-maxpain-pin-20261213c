import os
import pathlib

TEXT = (
    "$51,180 Friday: $1.56B Deribit expiry 08:00 UTC, max pain "
    "$51,000; through $50,000, dealer hedging forces shorts to buy into "
    "the pin; void under $47,500."
)


def main():
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
