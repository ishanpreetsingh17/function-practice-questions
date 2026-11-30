def banking_system(**customer):

    print("customer with Balances:", customer)

    total_cust = len(customer)
    print("Total Customers in Bank:", total_cust)

    total = sum(customer.values())
    print("Total Bank Balance:", total)

    high_bal = max(customer.values())
    print("Highest Bank Balance", high_bal)

    low_bal = min(customer.values())
    print("Lowest Bank Balance:", low_bal)

    avg_bal = total / len(customer)
    print("Average Bank Balance:", avg_bal)

    premium= 0
    standard = 0
    basic = 0

    for cust, bal in customer.items():
        if bal >= 100000:
            print("Premium Customer,", cust)
            premium += 1
        elif bal >= 50000 and bal <= 99999:
            print("Standard Customer,", cust)
            standard += 1
        elif bal < 50000:
            print("Basic Customer,", cust)
            basic += 1

    print("Total Premium Customer:", premium)

    print("Total Standard Customer:", standard)

    print("Total Basic Customer:", basic)

    for custo, bala in customer.items():
        if bala > 0:
            print("Positive Balance,", custo)
        elif bala < 0:
            print("Negative Balance,", custo)
        else:
            print("Zero Balance,", custo)

    
banking_system(simar = 100000, aman = 60000, bob = 45000, joseph = 0, Jacob = -2000)
