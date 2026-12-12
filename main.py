"""Entry: the letter a friend needs after a crypto mistake.

A short, steady letter: the sting is normal, don't make a second
decision just to erase the embarrassment of the first, and you
don't have to win it back tonight.
"""

import os

# Revision note: the letter validates first, teaches second, and
# ends with presence ("I'm in your corner") instead of advice.
ENTRY = """Hey,

I know that sick, quiet feeling after you hit buy and the chart immediately proves you wrong. It doesn't mean you're foolish; it means you're new at something designed to make new people feel rushed.

Here's the lesson I wish I'd kept: never make a second decision just to erase the embarrassment of the first. Sit on your hands, write down what happened, and let the sting cool before you touch anything again.

You don't have to win it back tonight. You just have to still be here, a little steadier, when the next lesson comes.

I'm in your corner."""


def main() -> None:
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
