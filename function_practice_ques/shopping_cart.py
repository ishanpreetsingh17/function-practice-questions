def shopping_cart (name, **product_price):
    print(f"Customer Name:", name)

    print(f"Items:", product_price)

    bill = sum(product_price.values())
    print("Bill before discount:", bill)

    discount = 0

    discount_ = 0

    expen_one = max(product_price.values())
    print("The expensive item from cart:", expen_one)

    cheapest_one = min(product_price.values())
    print("The cheapest item from cart:", cheapest_one)

    if bill >= 25000:
        discount = bill * 0.3
        print("Discount:", (discount))
    elif bill >= 5000 and bill < 25000:
        discount_ = bill * 0.15
        print("Discount:", (discount_))


    if discount >= 7500:
        print("You are Qualified for free delivery")
    elif discount_ >= 750 and discount_ < 7500:
        print("You are not qualified for free delivery" \
        "Better luck " \
        "Next time !!!")

    if discount_ >= 750 and discount_ < 7500:
        total_bill = bill - discount_
        print("Bill After deducted discount:", total_bill)

    elif discount >= 7500:
        total_billl = bill - discount
        print("Bill After deducted discount:", total_billl)

shopping_cart("Arshpreet Singh", groceries = 5000, shirt = 4500, trousers = 5500, watch = 50000, shoes = 9000)

