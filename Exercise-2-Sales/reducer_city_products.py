#!/usr/bin/env python3

import sys

current_key = None
total_sales = 0
results = {}

for line in sys.stdin:
    line = line.strip()

    if not line:
        continue

    key, price = line.split("\t")
    price = float(price)

    if key == current_key:
        total_sales += price
    else:
        if current_key is not None:
            city, product = current_key.split("_", 1)

            if city not in results:
                results[city] = []

            results[city].append((total_sales, product))

        current_key = key
        total_sales = price

if current_key is not None:
    city, product = current_key.split("_", 1)

    if city not in results:
        results[city] = []

    results[city].append((total_sales, product))

print("TOP PRODUCT PER CITY")
print("=" * 40)

for city in sorted(results):
    results[city].sort(reverse=True)
    sales, product = results[city][0]
    print(f"{city}: {product} - ₹{sales:,.2f}")
