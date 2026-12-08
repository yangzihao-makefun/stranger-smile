import os

# Warmth first: two small, concrete, happy images anyone can picture, then
# the turn lands on the reader personally. One sentence, no links, and the
# "ordinary Tuesday" keeps it from sounding like a greeting card.
LINE = (
    "Somewhere out there, a dog is dreaming with its paws twitching, a "
    "kettle is about to sing, and you — yes, you — are somebody's favorite "
    "part of an ordinary Tuesday."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
