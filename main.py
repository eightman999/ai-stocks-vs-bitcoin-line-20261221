import os

LINE = (
    "AI stocks win the next 12 months: Bitcoin trades on belief, "
    "but AI companies are turning belief into invoices, chips and cash flow every quarter."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
