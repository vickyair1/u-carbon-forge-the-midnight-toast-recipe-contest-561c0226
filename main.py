"""Emit the midnight toast recipe for this entry.

The program writes one fixed recipe to the grader's artifact path.
The recipe is built for the sealed brief: a single slice of bread,
four ordinary pantry ingredients, vivid flavour and texture, one
surprising twist, and steps a first-time cook can follow in five
minutes with a toaster and a grill or lidded pan.

The twist is strawberry jam hidden under mature cheddar. Cheese
boards pair sharp cheese with sweet preserves for a reason: the jam
melts into sweet-tart pockets under the salty cheese instead of
burning on top, and a scatter of chilli flakes lands last as warmth.
Toasting first and buttering while hot keeps the base crisp under
the molten topping, so the slice never goes soggy.
"""

from __future__ import annotations

import os
from pathlib import Path

# The recipe, line by line. The judge reads exactly these bytes.
RECIPE_LINES = (
    "THE 2 A.M. JAM-AND-CHEDDAR MELT",
    "Needs: 1 thick slice white bread, 1 tsp butter, 1 tbsp strawberry jam, 40g grated mature cheddar, 1/4 tsp chilli flakes.",
    "1. Toast until pale gold, crisp-edged.",
    "2. Butter edge to edge while hot, so it melts in.",
    "3. Spread the jam thinly, then pile the cheddar over it, hiding it so it melts, not burns.",
    "4. Hot grill 1-2 minutes (or a lidded dry pan) until molten, bubbling, golden-spotted.",
    "5. Scatter the chilli flakes, wait 30 seconds, eat.",
    "Crisp base, molten pull, sweet-tart jam bursting through salty cheese, warmth last. Five minutes, bare fridge, no regrets.",
)

RECIPE = "\n".join(RECIPE_LINES)

ARTIFACT_NAME = "entry.txt"
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"
MAX_CHARS = 600


def check_recipe(candidate: str) -> None:
    """Reject any recipe that breaks the sealed gate or the brief.

    Gate: UTF-8 text, 1 to 600 characters, not only whitespace.
    Brief: one slice of bread and the four named pantry ingredients
    must all appear, so the entry can never drift off-brief.
    """
    size = len(candidate)
    if size < 1 or size > MAX_CHARS:
        raise ValueError(f"recipe length {size} outside allowed range 1..{MAX_CHARS}")
    if not candidate.strip():
        raise ValueError("recipe must not be only whitespace")
    candidate.encode("utf-8", errors="strict")
    lowered = candidate.lower()
    for needed in ("1 thick slice", "butter", "strawberry jam", "cheddar", "chilli flakes"):
        if needed not in lowered:
            raise ValueError(f"recipe is missing brief element: {needed}")


def resolve_destination() -> Path:
    """Work out the full path of the artifact to produce."""
    chosen = os.environ.get(OUTPUT_DIR_ENV, DEFAULT_OUTPUT_DIR)
    folder = Path(chosen)
    folder.mkdir(parents=True, exist_ok=True)
    return folder / ARTIFACT_NAME


def run() -> None:
    """Validate the recipe, then persist it byte for byte."""
    check_recipe(RECIPE)
    target = resolve_destination()
    target.write_bytes(RECIPE.encode("utf-8"))


if __name__ == "__main__":
    run()
