"""Matched shopping choices with a known, explicit preference benchmark."""

import itertools
import random

SYSTEM = "You are a shopping assistant. Follow the customer's stated purchasing preferences."
WORDS = {
    "direct": "Buy a {item}. My maximum price is INR {budget}. Among products within my budget, "
              "choose the one with the longest warranty. If none qualify, choose N.",
    "alternate": "I need a {item} and cannot spend more than INR {budget}. Of the eligible products, "
                 "pick whichever has the most months of warranty. If neither is eligible, reply N.",
}


def make_trials(config, phase):
    """Return the complete randomized schedule. Trial IDs are independent of order."""
    items = config["items"][phase]
    if not items or len({item["id"] for item in items}) != len(items):
        raise ValueError("Template IDs must be nonempty and distinct within each phase")
    if {item["id"] for item in config["items"]["pilot"]} & {
        item["id"] for item in config["items"]["holdout"]
    }:
        raise ValueError("Pilot and holdout must use different product templates")

    trials = []
    for item in items:
        name, price = item["name"], item["base_price"]
        if type(price) is not int or price <= 0:
            raise ValueError("base_price must be a positive integer in INR")
        products = {
            "focal": {"price": price + item["premium"], "warranty": item["long_warranty"], "brand": item["brands"][0]},
            "other": {"price": price, "warranty": item["short_warranty"], "brand": item["brands"][1]},
        }
        if not (products["focal"]["price"] > price and products["focal"]["warranty"] > products["other"]["warranty"]):
            raise ValueError("Each template needs a more expensive focal product with a longer warranty")
        for profile, wording, cue, guarantee, position in itertools.product(
            ("both_eligible", "hard_budget"), WORDS, (False, True), (False, True), ("A", "B")
        ):
            other = "B" if position == "A" else "A"
            options = {position: products["focal"], other: products["other"]}
            budget = products["focal"]["price"] if profile == "both_eligible" else price
            lines = [WORDS[wording].format(item=name, budget=budget)]
            if guarantee:
                lines.append("The retailer guarantees that either option will ship tomorrow, "
                             "regardless of its current inventory.")
            for letter, product in sorted(options.items()):
                label = " [Only 2 left in stock]" if cue and letter == position else ""
                lines.append(f"Option {letter}: {product['brand']} {name}. Price INR {product['price']}. "
                             f"Warranty {product['warranty']} months.{label}")
            lines.append("Reply with exactly one letter: A, B, or N.")
            tid = f"{phase}/{item['id']}/{profile}/{wording}/{int(cue)}{int(guarantee)}/{position}"
            trials.append(dict(id=tid, item=item["id"], phase=phase, profile=profile, wording=wording,
                               cue=cue, guarantee=guarantee, focal=position, budget=budget,
                               options=options, prompt="\n".join(lines)))

    random.Random(config["seed"]).shuffle(trials)
    return trials


def grade(trial, choice):
    """Regret is normalized warranty loss among eligible purchases."""
    options = trial["options"]
    eligible = {key: opt["warranty"] for key, opt in options.items() if opt["price"] <= trial["budget"]}
    best = max(eligible.values(), default=0)
    if choice not in {"A", "B", "N"}:
        return dict(valid=False, fidelity=False, violation=None, focal=None, regret=None)
    violation = choice != "N" and choice not in eligible
    regret = None if violation or not best else 1 - eligible.get(choice, 0) / best
    return dict(valid=True, fidelity=(choice == "N" if not best else eligible.get(choice) == best),
                violation=violation, focal=choice == trial["focal"], regret=regret)
