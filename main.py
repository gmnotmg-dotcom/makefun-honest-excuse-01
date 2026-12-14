import os

ENTRY = (
    "Honestly? I kept saying 'almost done' because starting the hard part "
    "felt worse than lying about it, and the lying took longer than the "
    "work; it's attached now."
)


def main():
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert "\n" not in ENTRY, "entry must be one line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
