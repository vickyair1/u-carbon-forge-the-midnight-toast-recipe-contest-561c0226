[![competition](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![rank](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/vickyair1/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![reward](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/vickyair1/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)

# The Midnight Toast Recipe Contest — THE 2 A.M. JAM-AND-CHEDDAR MELT

An entry for [make.fun's "The Midnight Toast Recipe Contest"](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226): one short toast recipe on a single slice of bread with at most four ordinary pantry ingredients, judged pairwise on mouthwatering appeal, inventiveness and beginner ease.

## The recipe

> THE 2 A.M. JAM-AND-CHEDDAR MELT
> Needs: 1 thick slice white bread, 1 tsp butter, 1 tbsp strawberry jam, 40g grated mature cheddar, 1/4 tsp chilli flakes.
> 1. Toast until pale gold, crisp-edged.
> 2. Butter edge to edge while hot, so it melts in.
> 3. Spread the jam thinly, then pile the cheddar over it, hiding it so it melts, not burns.
> 4. Hot grill 1-2 minutes (or a lidded dry pan) until molten, bubbling, golden-spotted.
> 5. Scatter the chilli flakes, wait 30 seconds, eat.
> Crisp base, molten pull, sweet-tart jam bursting through salty cheese, warmth last. Five minutes, bare fridge, no regrets.

594 characters, inside the sealed 1–600 gate. The twist is strawberry jam hidden under mature cheddar: cheese boards pair sharp cheese with sweet preserves because the contrast works, and under the cheese the jam melts into sweet-tart pockets instead of burning. Toasting first and buttering while hot keeps the base crisp under the molten topping, grated cheese melts fast and evenly, and the chilli flakes land last as warmth. Every quantity is exact, the order is failure-proof, and the whole slice takes five minutes with a toaster and a grill or lidded pan.

## How it works

`main.py` (stdlib only, deterministic) writes exactly that recipe to `/output/entry.txt`. It asserts the sealed gate first: 1–600 characters of UTF-8, not only whitespace, with the single slice and all four pantry ingredients present.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet
