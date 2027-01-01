'''
1. Create a function to process student marks.
2. Identify each student's grade.
3. Marks 90 or above → Grade A.
4. Marks 75 or above → Grade B.
5. Marks 50 or above → Grade C.
6. Otherwise → Fail.
7. Print student name, marks and grade.
'''

# students = {
#         "Nandha": 95,
#         "Arun": 45,
#         "Kumar": 75,
#         "Ravi": 35,
#         "Manoj": 85
#     }
# def student(students):
#
#     for name, mark  in students.items():
#         if mark >= 90:
#             grade = "A"
#
#         elif mark >= 75:
#             grade = "B"
#
#         elif mark >= 50:
#             grade = "C"
#
#         else:
#             grade = "Fail"
#
#     print(f"student {name},marks {mark} and grade {grade}")
#         #the mistake what I am doing here is indendation where we to pass the print statement
#         #where we have to put the dictionary block code
#
# student(students)

'''
1. Create a function to process employee salaries.
2. Salary above ₹40,000 → High salary.
3. Salary between ₹25,000 and ₹40,000 → Medium salary.
4. Salary below ₹25,000 → Low salary.
5. Calculate a 10% bonus for high-salary employees.
6. Display the employee name, salary and bonus.
'''
# employees = {
#     "Nandha": 45000,
#     "Arun": 25000,
#     "Kumar": 35000,
#     "Ravi": 20000,
#     "Manoj": 55000
# }
#
# def employee(employees):
#
#     for name, salary in employees.items():
#
#         bonus = 0
#
#         if salary > 40000:
#             category = "High salary"
#             bonus = salary * 10 / 100
#
#         elif 25000 <= salary <= 40000:
#             category = "Medium salary"
#
#         else:
#             category = "Low salary"
#
#         print(f"Name: {name}, Salary: {salary}, Category: {category}, Bonus: {bonus}")
#
# employee(employees)

#3
'''
1. Create a function to calculate the total price.
2. Calculate the total number of products.
3. If total is above ₹2,500, apply a 15% discount.
4. If total is above ₹1,500, apply a 10% discount.
5. Otherwise, no discount.
6. Return the final amount.
'''

# products = [
#     ("Shirt", 500),
#     ("Shoes", 1200),
#     ("Watch", 800),
#     ("Bag", 600)
# ]
#
# def calculate_total(products):
#     total = 0
#     count = 0
#
#     for name, price in products:
#         total += price
#         count += 1
#
#     if total > 2500:
#         discount = total * 0.15
#     elif total > 1500:
#         discount = total * 0.10
#     else:
#         discount = 0
#
#     final_amount = total - discount
#
#     return count, total, final_amount
#
#
# count, total, final_amount = calculate_total(products)
#
# print("Total products:", count)
# print("Total price:", total)
# print("Final amount:", final_amount)


#4
'''
1. Create separate functions for deposit, withdrawal and balance enquiry.
2. Deposit amount must be positive.
3. Withdrawal must not exceed the available balance.
4. Reject negative amounts.
5. Use a `while` loop to repeatedly display the banking menu.
6. Enter 0 to exit the program.
'''
#bit difficult for me solve
# def withdraw(account, amount):
#
#     if amount > 0:
#
#         if amount <= account["balance"]:
#
#             account["balance"] -= amount
#
#             print("Withdrawal successful")
#
#         else:
#             print("Insufficient balance")
#
#     else:
#         print("Invalid withdrawal amount")
#
#     return account["balance"]
#
#
# account = {
#     "name": "Nandha",
#     "balance": 10000
# }
#
# while True:
#
#     amount = int(input("Enter withdrawal amount (0 to exit): "))
#
#     if amount == 0:
#         break
#
#     balance = withdraw(account, amount)
#
#     print("Available Balance:", balance)

'''
1. Display products with stock available.
2. Identify out-of-stock products.
3. Identify products with stock below 5.
4. Skip products with zero stock using `continue`.
5. Stop processing when a product named `"Exit"` is encountered using `break`.
6. Return the list of low-stock products.
'''
# inventory = {
#     "Laptop": 15,
#     "Mouse": 0,
#     "Keyboard": 8,
#     "Monitor": 20,
#     "Printer": 3
# }
#
# def stock(inventory):
#
#     low_stock = []
#
#     for item, quantity in inventory.items():
#
#         if item == "Exit":
#             break
#
#         if quantity == 0:
#             print(f"Out of stock: {item}")
#             continue
#
#         print(f"Available product: {item}, Stock: {quantity}")
#
#         if quantity < 5:
#             print(f"Low stock: {item}")
#             low_stock.append(item)
#
#     return low_stock
#
#
# print("Low-stock products:", stock(inventory))


'''
1. Calculate the attendance percentage for every student.
2. Count the number of present days.
3. Count the number of absent days.
4. Attendance 75% or above → Eligible.
5. Otherwise → Not eligible.
6. Display each student's attendance report.
'''
attendance = {
    "Nandha": ["P", "P", "A", "P", "P"],
    "Arun": ["A", "P", "A", "P", "A"],
    "Kumar": ["P", "P", "P", "P", "P"],
    "Ravi": ["P", "A", "P", "A", "P"]
}

def attendance_report(attendance):

    for name, status in attendance.items():

        present = 0
        absent = 0

        for day in status:

            if day == "P":
                present += 1

            elif day == "A":
                absent += 1

        total = len(status)

        if total == 0:
            print(name, "No attendance records")
            continue

        percentage = (present / total) * 100

        if percentage >= 75:
            print(name, percentage, "Eligible")

        else:
            print(name, percentage, "Not Eligible")

        print(f"Present days: {present} out of {total}")
        print(f"Absent days: {absent} out of {total}")
        print()


attendance_report(attendance)