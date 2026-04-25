def Student_Grade_System(name, g1, g2, g3):
    average = (g1 + g2 + g3) / 3

    if average >= 40:
        status = "Pass"
    else:
        status = "Fail"

    return f"Average grade: {average:.2f}, Status: {status}"


if __name__ == '__main__':
    name = input()
    g1 = float(input())
    g2 = float(input())
    g3 = float(input())

    print(Student_Grade_System(name, g1, g2, g3))