#!/usr/bin/python3
def average_price(products, category):
    total = 0
    count = 0

    for product in products:
        if product["category"] == category:
            total += product["price"]
            count += 1

    if count == 0:
        return 0
    return total / count


items = [{"category": "book", "price": 15}]
print(average_price(items, "toy"))
