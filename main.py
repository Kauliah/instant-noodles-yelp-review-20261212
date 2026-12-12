"""Print one instant-noodle Yelp review and save it as the entry."""

import os

LINE = (
    "★★☆☆☆ Would not return, but he bought twelve of us for "
    "'emergencies' — at 2:06 on a Tuesday, his blank 9am slides "
    "qualified, so I'm dinner and my 11 siblings are hostages, "
    "not groceries."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
