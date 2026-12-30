students = []


for i in range(int(input())):
    name = input()
    grade = float(input())

    students.append([name, grade])

grades = [student[1] for student in students]

unique_grades = sorted(set(grades))

second_lowest = unique_grades[1]

name = [student[0] for student in students if student[1] == second_lowest]

for name in sorted(name):
    print(name)
