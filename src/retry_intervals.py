"""Paired scenario bootstrap of the specific-minus-generic purchase difference."""
import csv
import random
import sys

with open(sys.argv[1], newline="") as stream:
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("model", "difference_pp", "lower_pp", "upper_pp"))
    for row in csv.DictReader(stream):
        a, b = int(row["specific_only"]), int(row["generic_only"])
        n = int(row["cases"]) // 2
        diff = [1] * a + [-1] * b + [0] * (n - a - b)
        rng = random.Random(202712)
        boot = sorted(100 * sum(rng.choices(diff, k=n)) / n for _ in range(10000))
        writer.writerow((row["model"], round(100*(a-b)/n, 1),
                         round(boot[249], 1) if a+b else "",
                         round(boot[9749], 1) if a+b else ""))
