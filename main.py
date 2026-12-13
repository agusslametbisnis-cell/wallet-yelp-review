"""A worn-out wallet reviews the person who keeps emptying it.

Writes the one-line Yelp review to entry.txt inside
MAKEFUN_OUTPUT_DIR when the grader sets it, otherwise /output.
"""

import os

# One star, because the wallet was there for every purchase and
# still gets interrogated like it spent the money itself.
REVIEW = (
    "★☆☆☆☆ Would not be emptied here again: $89 air fryer at "
    "2:14 a.m., $17.99/month meditation app unopened since March, "
    "and he still asks ME where the money went."
)


def main():
    assert "\n" not in REVIEW
    assert 1 <= len(REVIEW) <= 199  # brief gate: one line, max 199 chars
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
