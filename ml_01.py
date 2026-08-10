import csv
import random as rd

filename = "marks.csv"
subjects = ["Phy", "math", "chem", "bio"]
students = []

for i in range(1, 101):
    roll = i
    marks = {
        "phy": rd.randint(40, 100),
        "math": rd.randint(40, 100),
        "chem": rd.randint(40, 100),
        "bio": rd.randint(40, 100)
    }
    students.append([roll, marks["phy"], marks["math"], marks["chem"], marks["bio"]])

with open(filename, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["roll"] + subjects)
    writer.writerows(students)
