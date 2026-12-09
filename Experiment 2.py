
# 1. Nested Lists

print("NESTED LISTS")

students = []

n = int(input("Enter number of students: "))

for i in range(n):
    print("\nStudent", i + 1)
    name = input("Enter student name: ")
    score = float(input("Enter student grade: "))
    students.append([name, score])

grades = sorted(set(student[1] for student in students))

second_lowest = grades[1]

print("\nStudents with the second-lowest grade:")

for student in sorted(students):
    if student[1] == second_lowest:
        print(student[0])


# 2. Finding the Percentage

print("\nFINDING THE PERCENTAGE")

n = int(input("Enter number of students: "))

marks = {}

for i in range(n):
    print("\nStudent", i + 1)
    name = input("Enter student name: ")
    scores = list(map(float, input("Enter marks separated by spaces: ").split()))
    marks[name] = scores

query_name = input("\nEnter student name to find average: ")

average = sum(marks[query_name]) / len(marks[query_name])

print("Average marks: {:.2f}".format(average))
