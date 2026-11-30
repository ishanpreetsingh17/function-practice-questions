def emp_salary_analyzer(**multiple_emp):

    print("Employee Name:", multiple_emp)

    total = sum(multiple_emp.values())
    print("Total Salary of Employees:", total)

    high_sal = max(multiple_emp.values())
    print("Highest Salary:", high_sal)

    low_sal = min(multiple_emp.values())
    print("Lowest Salary:", low_sal)

    avg = total / len(multiple_emp)
    print("Average Employee's Salary:", avg)

    for name, salary in multiple_emp.items():
        if salary >= 70000:
            print(name, "High Salary")
        elif salary >=40000 and salary < 70000:
            print(name, "Medium Salary")
        else:
            print(name, "Low Salary")

emp_salary_analyzer(aman = 45000, jacob = 10000, amrit = 950000)

