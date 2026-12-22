def print_result(name, m1, m2, m3):
    total = m1 + m2 + m3
    avg = total / 3
    if avg >= 80:
        g = "A"
    elif avg >= 70:
        g = "B"
    elif avg >= 60:
        g = "C"
    else:
        g = "F"
    print("Name:", name)
    print("Total:", total)
    print("Average:", avg)
    print("Grade:", g)


if __name__ == "__main__":
    print_result("Ali", 80, 70, 90)
    