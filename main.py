import os

LINE = (
    "$50,850 Friday: $1.57B Dec-18 08:00 UTC options pin at $51,000 "
    "max pain; hedging 17,846 calls forces dealers to buy through "
    "$48,745 as shorts cover at expiry."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(os.path.join(out_dir, "entry.txt"), 0o644)


if __name__ == "__main__":
    main()
