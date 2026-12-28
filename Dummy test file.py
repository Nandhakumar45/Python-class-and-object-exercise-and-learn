#1
# employees = [
#     ("Arun", 25000),
#     ("Ravi", 45000),
#     ("Kumar", 65000),
#     ("John", 30000),
#     ("David", 80000)
# ]
#
# for name, salary in employees:
#     if salary > 50000:
#         print(f"Employee {name}, Salary ₹{salary}: High Salary")
#     else:
#         print(f"Employee {name}, Salary ₹{salary}: Normal Salary")

#2
# images = [90, 45, 80, 0, 95, 30, 85]
#
# passed = 0
# failed = 0
# for score in images:
#
#     if score == 0:
#         print("Invalid", score)
#         continue
#
#     if score >= 80:
#         passed += 1
#         print("Pass", score)
#
#
#     else:
#         failed += 1
#         print("Fail", score)
#
#
# print("Total Passed:", passed)
# print("Total Failed:", failed)

#3
# patients = [
#     ("P101", "Arun", 25),
#     ("P102", "Ravi", 15),
#     ("P103", "John", 65),
#     ("P104", "Kumar", 45)
# ]
#
# child = []
# adult = []
# senior = []
#
# for id, name, age in patients:
#
#     if age < 18:
#         category = "Child"
#         child.append((id, name, age))
#
#     elif age < 60:
#         category = "Adult"
#         adult.append((id, name, age))
#
#     else:
#         category = "Senior"
#         senior.append((id, name, age))
#
#     print(f"Patient ID: {id}, Name: {name}, Age: {age}, Category: {category}")
#
# print("Children:", child)
# print("Adults:", adult)
# print("Seniors:", senior)

#4
# patient_ids = [
#     "P101", "P102", "P101",
#     "P103", "P104", "P102"
# ]
#
# unique_ids = set()
# duplicate_ids = set()
#
# for patient in patient_ids:
#
#     if patient in unique_ids:
#         duplicate_ids.add(patient)
#
#     else:
#         unique_ids.add(patient)
#
# print("Unique Patient IDs:", unique_ids)
# print("Duplicate Patient IDs:", duplicate_ids)

# student = input("Enter the name:").strip()
# marks = [78, 99, 88, 48, 34]
# total = 0
# for mark in marks:
#     total += mark
# average = total / 5
#
# if average > 90:
#     grade = "A"
# elif 75 < average < 89:
#     grade = "B"
# elif 60 < average < 74:
#     grade = "C"
# else:
#     grade = "Fail"
#
# High_marks = max(marks)
# Low_marks = min(marks)
#
# print(f"Student{student}\n"
#       f"Total Marks{total}\n"
#       f"Average{average}\n"
#       f"High Marks{High_marks}\n"
#       f"Low Marks{Low_marks}\n"
#       f"Grade {grade}\n")





















