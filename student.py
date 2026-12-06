students_records = {
    input("Enter student name: "): input("Enter student admission number:")
}
def students_records(name,adm):
    students_records.append(name,adm)
# Register a new student
students_records[input("Enter new student's name: ")]  = input("Enter new student's admission number:")

#view all students
print(students_records)
  
#search a student using their admission number
#print(students_records.get(input("Enter admission number of student: ")))

#update a student
#students_records[input("Enter extisting student name: ")] = input("Enter the new student name: ")
#print(students_records)

#Delete a student
#del students_records[input("Enter student name to be removed: ")]

#calculate average
"""
from project1 import total
def average(total):
    average = total/5
    return average
print(average)
"""

#printing available options
print("_________Available options_____________")
print("Register a new student")
print("View all registered students")
print("Search for a student using their admission number")
print("Update a student's details")
print("Delete a student record")
print("Calculate and display a student's average marks")
