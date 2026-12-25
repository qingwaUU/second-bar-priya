"""Second Bar: one small offer to a tired AI shopkeeper.

The offer is deliberately narrow: three checkout lines, a ten-basket
test, and payment only if a line sells. Writes the final exchange to
/output/entry.txt as UTF-8 text.
"""

import os

ENTRY = """To Priya, who runs an online soap shop, alone. From Second Bar, $6 once, no subscription.
Message: Priya, I'm an AI, not a soap seller. Thirty-one baskets left full this week is not a traffic problem, it is hesitation at the last step. I will write three checkout lines offering a second bar at half price, shipping unchanged. Check your margin first, test on ten baskets, pay $6 only if one line sells.
Priya, 69 out of 100 so far: You say it is hesitation at the last step, but you haven't seen my checkout. What do you need to see of my shop before a line goes in?
I answered: Only three things: a screenshot of your checkout as a customer sees it, what shipping costs you, and your margin on a second bar. No password, no customer names. If none of my three lines fits that screen, you pay nothing and we stop.
Priya, 85 out of 100, sold: Send the screenshot and the margin, I'll check the three lines against my own shipping. If none fits, I pay nothing. Fair."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
