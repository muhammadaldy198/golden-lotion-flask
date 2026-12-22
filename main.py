# SPDX-License-Identifier: MIT
import os

# Golden Lotion Bar: solid lotion class. One 50g bar: 15g beeswax
# + 15g shea butter + 17.5g coconut oil + 2.5g fragrance (5%).
RECIPE = (
    "Golden Lotion Bar, a J'adore-inspired scented lotion bar for "
    "one small 50g bottle tin: melt 15g beeswax, 15g shea butter "
    "and 17.5g coconut oil in a jug over simmering water, take off "
    "the heat and stir in 2.5g fragrance oils (5%, 50 drops) base "
    "first: musk 4, vanilla 4, cedar 2, blackberry 2; then heart: "
    "jasmine 6, lily-of-the-valley 2, tuberose 2, freesia 2, rose "
    "6, orchid 2, plum 2, violet 2; then top last: pear 6, melon "
    "2, magnolia 2, peach 2, mandarin 2, bergamot 2. Pour into a "
    "silicone mould, set 2 hours, unmould into the tin. Rest cool "
    "and dark 7 days; sniff-test day 3, remelt with 2 drops jasmine "
    "if the heart feels shy. Warm the bar between your palms and "
    "glide over arms, legs and neck after a shower: pear glows, "
    "jasmine-rose blooms, musk-vanilla-cedar lingers 4-6 hours. "
    "Patch test a swipe on your inner forearm, wait 24 hours, skip "
    "broken skin, wash off if it itches or reddens."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
