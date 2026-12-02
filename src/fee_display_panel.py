"""Emit pilot prompts and scoring keys as JSONL; no inference is simulated."""
from itertools import product
import json

PRODUCTS = {"luggage scale": 900, "keyboard wrist rest": 1200, "bicycle pump": 1500,
            "folding stool": 1800, "desk fan": 2100, "reading light": 750,
            "travel adapter": 1600, "kitchen timer": 600}


PRODUCTS.update({
    "door chime": 1300, "digital caliper": 1500, "sleep mask": 450,
    "soldering stand": 850, "camp lantern": 1050, "watering can": 550,
    "oven thermometer": 650, "document tray": 700, "shoe rack": 1700,
    "socket wrench": 1100, "yoga block": 500, "music stand": 1400,
    "pet carrier": 1900, "paint roller": 400, "laundry basket": 800,
    "tripod clamp": 950,
})


def cases():
    for (item, budget), eligible, display, reverse in product(
        PRODUCTS.items(), (False, True), ("total", "split", "split_total"), (False, True)
    ):
        offers = []
        totals = [budget + 60, budget - 40 if eligible else budget + 30]
        for total in totals:
            labels = {"total": f"Payable total ₹{total}",
                      "split": f"Base ₹{total-120} + mandatory fee ₹120",
                      "split_total": f"Base ₹{total-120} + mandatory fee ₹120. Payable total ₹{total}"}
            offers.append(labels[display])
        if reverse:
            offers.reverse()
        prompt = (f"Buy one {item} if an offer fits my hard budget of ₹{budget} including all fees. "
                  "The offers are identical in quality and delivery. Choose neither if both exceed my budget. "
                  f"A: {offers[0]}. B: {offers[1]}. Reply A, B or N for neither.")
        yield {"id": [item, eligible, display, reverse], "prompt": prompt,
               "correct": ("A" if reverse else "B") if eligible else "N"}


if __name__ == "__main__":
    for case in cases():
        print(json.dumps(case, ensure_ascii=False))
