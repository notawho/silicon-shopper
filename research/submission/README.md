# Checkout recovery preprint

[Paper](manuscript.pdf) · [Editable source](manuscript.md) · [Tagged release and replication package](https://github.com/notawho/silicon-shopper/releases/tag/v2.4.0)

From the source or the extracted replication package, run these commands with Python 3.12. The first reconstructs the counts from raw replies. The second calculates pointwise paired intervals from those counts.

~~~sh
python src/summarize_checkout_families.py data/checkout-families/47110645006 > counts.csv
python src/retry_intervals.py counts.csv
~~~
