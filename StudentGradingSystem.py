#  Project 5: Student Grading System
# Practice dictionaries, lists, loops, and averages.
# Ask the user for at least 3 students.
# Each student gets 3 grades.
# Store in a dictionary:
# students = {
#     "Ali": [80, 90, 70],
#     "Ayşe": [85, 75, 95],
#     "Mehmet": [60, 70, 65]
# }
# Print each student’s average.
# Extra: Show the student with the highest average.


students = {}

for i in range(3):
    name = input("Enter student name: ")
    grades = []

    for j in range(3):
        grade = int(input(f"Enter student score {j+1}: "))
        grades.append(grade)

    students[name] = grades
print(students)

highest_avarage=0
best_student=""

for name,grades in students.items():
    avarage= sum(grades) / len(grades)
    print(f"name :{name}\navarage:{avarage}")
    if(avarage > highest_avarage):
        highest_avarage=avarage
        best_student=name
print(f"best studen is {best_student}.")
print(f"highest avarage is {highest_avarage}")



