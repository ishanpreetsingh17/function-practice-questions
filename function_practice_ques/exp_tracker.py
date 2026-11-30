def exp_tracker(**expenses):

    print("Expense:", expenses)

    total = sum(expenses.values())
    print("Sum of all Expenses:", total)

    high_exp = max(expenses.values())
    print("Highest Expense:", high_exp)

    high_cate = max(expenses, key=expenses.get)
    print("Highest Category of the Expense:", high_cate)

    low_exp = min(expenses.values())
    print("Lowest Expense:", low_exp)

    low_cate = min(expenses, key= expenses.get)
    print("Lowest Category of Expense:", low_cate)

    avg_exp = total / len(expenses)
    print("Average of all Expenses:", avg_exp)

    small = 0
    medium = 0
    large = 0

    for exp, amt in expenses.items():
        if amt <= 500:
            small += 1
            print("Small Expense:", exp, amt)
        elif amt >500 and amt <= 2000:
            medium +=1 
            print("Medium Expense:", exp, amt)
        elif amt > 2000:
            large += 1
            print("Large Expense:", exp, amt)

    print("Total Small Expenses:", small)
    print("Total medium Expenses:", medium)
    print("Total Large Expenses:", large)


exp_tracker(food = 300, shopping = 3000, travel = 1200, movie = 500)

