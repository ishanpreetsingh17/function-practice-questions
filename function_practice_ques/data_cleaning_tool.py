def data_cleaning_tool(**customer):

    print("Customer Name with Age:", customer)

    for  age in customer.values():
        if age >= 18:
            print("Valid Age")
        elif age < 18 or age == "" or age == 0:
            print("Invalid Age, Enter your Age")

    for name in customer.keys():
        cleared_name = name.strip()

        if cleared_name == "":
            print("Invalid Name")
        elif len(cleared_name) >= 3:
            print("Valid Name:", cleared_name)
        else:
            print("Name tooo Short")

    for name in customer.keys():
        print(name.title())

    for name, age in customer.items():
        if age >= 18 and len(name) >= 3:
            print("Valid Customer")
        else:
            print("Invalid Customer")

    valid_cust = 0
    invalid_cust = 0

    for name, age in customer.items():
        if age>= 18 and len(name) >= 3:
            valid_cust += 1
        elif age < 18 or len(name) < 3:
            invalid_cust += 1

    print("total no. of Valid customer:", valid_cust)

    print("Total No. of Invalid Customer:", invalid_cust)
    
    total_cust = valid_cust + invalid_cust
    print("Total number of Customer:", total_cust)

data_cleaning_tool(ishAAn = 23, jacoB = 17, siMAr = 19, bob = 0)
