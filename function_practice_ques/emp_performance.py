def emp_performance(**name):

    print("Employee with their Performance:", name)

    total = len(name)
    print("Total Employee in Company:", total)

    high_performance = max(name.values())
    print("Highest Performance Level:", high_performance)

    low_performance = min(name.values())
    print("Lowest Performance Level:", low_performance)

    avg_performance = sum(name.values()) / len(name)
    print("Average Performance of Employee:", avg_performance)

    excellent = 0
    good = 0
    avg = 0
    poor = 0

    for name_emp, performance in name.items():
        if performance >= 90:
            excellent += 1
            print("Excellent Performance,", name_emp)
        elif performance >= 70 and performance < 90:
            good += 1
            print("Good Performance,", name_emp)
        elif performance >= 50 and performance < 70:
            avg += 1
            print("Average Performance,", name_emp)
        elif performance < 50:
            poor += 1
            print("Poor Performance,", name_emp)

    print("Total Excellent Performance of Employee:", excellent)
    print("Total Good Performance of Employee:", good)
    print("Total Average Performance of Employee:", avg)
    print("Total Poor Performance of Employee:", poor)

emp_performance(aman = 95, bob = 70, jacob = 50, julia = 88, james = 65, Harry = 45)

