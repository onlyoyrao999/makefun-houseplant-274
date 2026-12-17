"""Write the houseplant's one-line complaint to /output/entry.txt."""
import os

LINE = (
    "Great news: after a week dry, I now qualify as both houseplant and "
    "fire hazard, so water me before I achieve tumbleweed."
)
assert 1 <= len(LINE) <= 160


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
