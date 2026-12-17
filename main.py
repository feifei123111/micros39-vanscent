"""Luxury vanilla-coffee room scent from ordinary kitchen staples.

Drafts considered:
1. Simmer pot only: coffee, vanilla, cinnamon. Classic and safe,
   but every entry will say some version of it.
2. Dry sachet for drawers. Lasts longer, scents a room weakly.
3. Simmer pot plus a coffee-grounds bowl by the door. Two layers:
   warm scent now, background scent for days. More "luxury hotel".
4. Vanilla extract on a warm light bulb. Old trick, fire-adjacent;
   the brief bans flammable solvents, so this is out on safety.
5. Coffee-bean candle holder. Pretty, but an open flame near beans
   and extract bottles is not a recipe to recommend.
6. Reed diffuser with carrier oil. Needs supplies beyond the kitchen.

Winner: draft 3. Everything is already in a normal kitchen, amounts
are exact, nothing touches skin, and the scent story (fresh espresso
softening into vanilla-cinnamon warmth) sells the luxury angle.
"""

import os

CARD = """\
VANILLA-COFFEE ROOM SCENT (simmer pot + scent bowl)

You need:
- Coffee beans or coarse grounds: 60 g (6 tbsp)
- Vanilla extract: 1 tsp (5 ml), or 1 split pod
- Cinnamon sticks: 2, lightly cracked
- Brown sugar: 1 tbsp (12 g)
- Orange peel: 2 wide strips (optional)
- Water: 750 ml

Method:
1. Everything into a small saucepan with the water.
2. Gentlest simmer, never a rolling boil, lowest heat
   for 45-60 minutes; top up water below half.
3. For staying power, set 40 g dry grounds + 3 drops
   vanilla in a bowl by the door; stir daily.

The scent: bright espresso first, settling into warm
vanilla, cinnamon and caramel - a luxury hotel that bakes.

Room scent only: never on skin, pan attended, no
flammable sprays or solvents near the heat.
"""


def _gate(text: str) -> None:
    body = text.strip()
    assert 1 <= len(body) <= 800, f"card is {len(body)} chars"
    assert "never on skin" in body and "60 g" in body


def main() -> None:
    _gate(CARD)
    out_dir = os.environ.get("ENTRY_OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(CARD)


if __name__ == "__main__":
    main()
