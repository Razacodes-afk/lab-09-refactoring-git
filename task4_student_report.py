PASS_MARK = 50  # Change to 40 in this one place to update the pass threshold
TOTAL_MARKS = 300


def get_status(mark):
    return "Pass" if mark >= PASS_MARK else "Fail"


def show_student_report(student_name, subject1, subject2, subject3):
    marks = [subject1, subject2, subject3]
    total = sum(marks)
    percentage = total / TOTAL_MARKS * 100

    print("Name:", student_name)
    for index, mark in enumerate(marks, start=1):
        print(f"Subject {index}: {get_status(mark)}")
    print("Total:", total)
    print("Percentage:", percentage)


if __name__ == "__main__":
    assert get_status(50) == "Pass"
    assert get_status(49) == "Fail"
    assert get_status(100) == "Pass"
    show_student_report("Ali", 60, 45, 90)