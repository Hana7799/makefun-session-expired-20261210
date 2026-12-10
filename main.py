"""Write the one-line session-expired notice to /output/entry.txt."""

import os

LINE = (
    "Your session expired 40 minutes in; please log in again: "
    "we kept every question, "
    "securely deleted your answers."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        # Local runs without a writable /output fall back to ./output.
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)


if __name__ == "__main__":
    main()
