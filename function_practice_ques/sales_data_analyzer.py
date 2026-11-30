def sales_data_analyzer(**products):
    print("Product with Sales Amount:", products)

    total = sum(products.values())
    print("Total Sales:", total)

    high = max(products.values())
    print("Highest Sales:", high)

    low = min(products.values())
    print("Lowest Sales", low)

    avg = total / len(products)
    print("Average Sales:", avg)

    total_no = len(products)
    print("Total No. of Sales:", total_no)

    excellent = 0
    good = 0
    average = 0
    poor = 0

    for product, sales in products.items():
        if sales >= 50000:
            excellent += 1
            print("Excellent:", product, sales)

        elif sales >= 25000 and sales <= 49999:
            good += 1
            print("Good:", product, sales)

        elif sales >= 10000 and sales<= 24999:
            average += 1
            print("Average:", product, sales)

        elif sales < 10000:
            poor += 1
            print("Poor:", product, sales)

    for product_1, amt in products.items():
        if amt == high:
            print("Highest Sales:", product_1, amt)
    for product_2, amount in products.items():
        if amount == low:
            print("Lowest Sales:", product_2, amount)

    print("Excellent Product:", excellent)
    print("Good Product:", good)
    print("Average Product:", average)
    print("Poor Product:", poor)

sales_data_analyzer(tv= 60000, ac = 26000, blender = 10000, microwave = 6000, fridge = 30000, ipad = 60000, phone = 100000)

