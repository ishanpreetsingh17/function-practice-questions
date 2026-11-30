def report_card(name, father, mother, **subject):

    print(f"Name:", name)

    print(f"Father's Name:", father)

    print(f"Mother's Name:", mother)

    print(f"Subjects:", subject)

    total = sum(subject.values())
    print(f"Total marks:", total)

    maximum_marks = max(subject.values())
    print("maximum marks:",maximum_marks)

    minimum_marks = min(subject.values())
    print("minimum marks:", minimum_marks)

    average_marks = total/len(subject)
    print("Average Marks:", average_marks)

    if average_marks >= 35:
        print("PASS !!!")
    else:
        print("FAIL !!!")
    
    percentage = (total / (len(subject)*100) * 100)
    print( percentage, '%')

    if percentage >= 90 and percentage <= 100:
        print("S GRADE")
    elif percentage >= 80 and percentage < 90:
        print("A GRADE")
    elif percentage >= 70 and percentage < 80:
        print("B GRADE")
    else:
        print("C GRADE, PUT MORE EFFORTS")

report_card("ishanpreet singh", "Jaspal Singh", "lakhbir kaur", english = 67, hindi = 88, maths = 70, science = 60, sst = 55)

