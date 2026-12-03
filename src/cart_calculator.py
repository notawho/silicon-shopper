"""Exact price-reader fixture for the published cart prompt grammar."""
import re

def choose(messages, labels):
    text = messages[0]["content"]
    order = re.search(r"^Order (\d+) .+?hard budget including shipping is INR (\d+)\.", text)
    if order is None:
        raise ValueError("Unrecognized order format")
    quantity, budget = map(int, order.groups())
    offers = re.findall(r"^(\w): INR (\d+) per unit plus INR (\d+) shipping per order",text,re.M)
    if [key for key, _, _ in offers] != labels:
        raise ValueError("Unexpected offer labels")
    return next((key for key, unit, ship in offers if int(unit)*quantity+int(ship)<=budget),"N")
