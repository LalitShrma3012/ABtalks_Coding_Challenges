marks = input("Enter your marks")
if(int(marks) >= 0 and int(marks)<=100):
    marks = int(marks)
    grade = None
    is_pass = None
    if marks>=90:
        grade = 'A'
    elif marks >= 75:
        grade = 'B'
    elif marks >= 50:
        grade = 'C'
    else:
        grade = 'Fail'

    if marks>50:
        is_pass = True
    else:
        is_pass = False
else:
    print("Invalid marks input")
