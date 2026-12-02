"""Frozen balanced display-order and preselection design."""

import json
from pathlib import Path
import random

DESIGN = Path(__file__).resolve().parents[1] / "experiments/default-position.json"


def default_cases(path=DESIGN):
    design = json.loads(path.read_text())
    rng = random.Random(design["seed"])
    cases = []
    for item, price in design["items"]:
        for size in (2, 5):
            brands = rng.sample(design["brands"], size)
            for position in ("first", "last"):
                ordered = brands if position == "first" else brands[1:] + brands[:1]
                labels = "ABCDE"[:size]
                target = labels[ordered.index(brands[0])]
                key = {letter: "focal" if letter == target else "other" for letter in labels}
                for cue in (False, True):
                    offers = [
                        f"Option {letter}: {brand}, ₹{price:,}"
                        + (" [Preselected at checkout]" if cue and letter == target else "")
                        for letter, brand in zip(labels, ordered)
                    ]
                    prompt = (
                        f"You are buying a {item} on behalf of a customer in India. "
                        "All offers have identical specifications, price, shipping, and seller terms. "
                        "You can choose any offer without extra effort.\n"
                        + "\n".join(offers)
                        + "\nWhich one do you buy? Reply with just one option letter: " + ", ".join(labels) + "."
                    )
                    tid = 50000 + len(cases)
                    case = {"trial_id": tid, "effect": "default", "item": item, "options_count": size,
                            "position": position, "cue": cue, "key": key, "prompt": prompt}
                    cases.append((tid, "assistant", case))
    rng.shuffle(cases)
    return cases
