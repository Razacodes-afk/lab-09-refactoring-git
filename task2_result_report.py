def calculate_average(marks):
    return sum(marks) / len(marks)


def get_grade(average):
    if average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    else:
        return "F"


def print_result(name, m1, m2, m3):
    marks = [m1, m2, m3]
    average = calculate_average(marks)
    print("Name:", name)
    print("Total:", sum(marks))
    print("Average:", average)
    print("Grade:", get_grade(average))


if __name__ == "__main__":
    assert calculate_average([80, 70, 90]) == 80.0
    assert get_grade(80) == "A"
    assert get_grade(70) == "B"
    assert get_grade(60) == "C"
    assert get_grade(59) == "F"
    print_result("Ali", 80, 70, 90)