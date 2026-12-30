'''
- Use a while loop.
- Salary above ₹40,000 → High salary.
- Salary between ₹20,000 and ₹40,000 → Medium salary.
- Below ₹20,000 → Low salary.
- Print employee name and salary category.
'''

employees = {
    "Nandha": 25000,
    "Kumar": 45000,
    "Arun": 55000,
    "David": 15000,
    "Sam": 35000
}

i = 0

employee = list(employees.keys())

while i < len(employee):

    name = employee[i]

    salary = employees[name]

    if salary > 40000:
        grade = "High salary"

    elif 20000 <= salary <= 40000:
        grade = "Medium salary"

    else:
        grade = "Low salary"

    print(f"{name} earns ₹{salary} - {grade}")

    i += 1

'''
- Print students who scored above 80.
- Count students who passed (marks >= 50).
- Count students who failed.
- Calculate the total marks.
'''

students = {
    "Nandha": 85,
    "Kumar": 35,
    "Arun": 95,
    "David": 45,
    "Sam": 75
}

student = list(students.keys())

i = 0
passed = 0
failed = 0
total = 0

while i < len(student):
    name = student[i]
    mark = students[name]

    if mark > 80:
        print(f"{name} scored above 80: {mark}")

    if mark >= 50:
        passed += 1

    else:
        failed += 1

    total += mark

    i += 1

print(passed)
print(failed)
print(total)

'''
- Stock equal to 0 → Out of stock.
- Stock between 1 and 5 → Low stock.
- Stock above 5 → Available.
- Count products in each category.
'''
products = {
    "Laptop": 10,
    "Mouse": 0,
    "Keyboard": 3,
    "Monitor": 25,
    "Phone": 5
}

i = 0
out = 0
low = 0
above = 0

product = list(products.keys())

while i < len(product):

    name = product[i]
    stock = products[name]

    if stock == 0:
        out += 1

    elif 1 <= stock <= 5:
        low += 1

    else:
        above += 1
    i += 1

print(out)
print(low)
print(above)

'''
- Experience >= 5 years and salary >= ₹40,000 → 15% bonus.
- Experience >= 5 years and salary below ₹40,000 → 10% bonus.
- Otherwise → 5% bonus.
- Calculate and print each employee's bonus.
'''
employees = {
    101: {"name": "Nandha", "salary": 25000, "experience": 2},
    102: {"name": "Kumar", "salary": 45000, "experience": 6},
    103: {"name": "Arun", "salary": 55000, "experience": 8},
    104: {"name": "David", "salary": 30000, "experience": 4},
    105: {"name": "Sam", "salary": 35000, "experience": 7}
}
i = 0
employee = list(employees.keys())

while i < len(employee):
    details = employees[employee[i]]
    salary = details["salary"]
    experience = details["experience"]
    name = details["name"]
    if salary >= 40000 and experience >= 5:
        bonus = (salary * 15 / 100)


    elif salary < 40000 and experience >= 5:
        bonus = (salary * 10 / 100)

    else:
        bonus = (salary * 5 / 100)

    total = salary + bonus

    i += 1

    print(f"{name} the current salary {salary} bonus {bonus} = {total}")

'''
- Use while True.
- Ask the user to enter a withdrawal amount.
- If amount is greater than balance, show insufficient balance.
- If amount is valid, deduct it.
- If amount is 0, terminate the program.
- Reject negative amounts.
'''

account = {
    "name": "Nandha",
    "balance": 50000
}

while True:

    amount = int(input("Enter withdrawal amount: "))

    if amount == 0:
        print("Transaction terminated")
        break

    elif amount < 0:
        print("Invalid amount")

    elif amount > account["balance"]:
        print("Insufficient balance")

    else:
        account["balance"] -= amount
        print("Remaining balance:", account["balance"])


'''
Requirements:
- Find the highest marks.
- Find the lowest marks.
- Identify the topper.
- Identify the lowest-scoring student.
- Calculate the average marks.
'''


students = {
    "Nandha": 85,
    "Kumar": 95,
    "Arun": 75,
    "David": 65,
    "Sam": 90
}

names = list(students.keys())

i = 0

highest = float("-inf")
lowest = float("inf")

topper = ""
lowest_student = ""

total = 0

while i < len(names):

    name = names[i]
    marks = students[name]

    if marks > highest:
        highest = marks
        topper = name

    if marks < lowest:
        lowest = marks
        lowest_student = name

    total += marks

    i += 1

average = total / len(names)

print("Highest:", highest)
print("Topper:", topper)

print("Lowest:", lowest)
print("Lowest student:", lowest_student)

print("Average:", average)


'''
- Calculate individual product totals.
- Calculate the overall cart value.
- If total exceeds ₹50,000, apply 10% discount.
- Otherwise, no discount.
- Print final payable amount.
'''


cart = {
    101: {"name": "Laptop", "price": 50000, "quantity": 1},
    102: {"name": "Mouse", "price": 500, "quantity": 2},
    103: {"name": "Keyboard", "price": 1500, "quantity": 2},
    104: {"name": "Monitor", "price": 12000, "quantity": 1},
    105: {"name": "Headphones", "price": 2000, "quantity": 2}
}

i = 0
ids = list(cart.keys())

overall = 0

while i < len(ids):

    details = cart[ids[i]]

    name = details["name"]
    price = details["price"]
    quantity = details["quantity"]

    product_total = price * quantity

    print(name, "=", product_total)

    overall += product_total

    i += 1

if overall > 50000:
    discount = overall * 10 / 100
else:
    discount = 0

final_amount = overall - discount

print("Overall:", overall)
print("Discount:", discount)
print("Final amount:", final_amount)


'''
- Use a while loop.
- Print every test case ID, name and status.
- Count passed, failed and blocked test cases.
- Calculate pass percentage.
- Print the final test execution summary.

'''

test_cases = {
    "TC001": {"name": "Login", "status": "Pass"},
    "TC002": {"name": "Logout", "status": "Fail"},
    "TC003": {"name": "Search", "status": "Pass"},
    "TC004": {"name": "Payment", "status": "Blocked"},
    "TC005": {"name": "Registration", "status": "Pass"}
}

passed = 0
failed = 0
blocked = 0

i = 0
test_case = list(test_cases.keys())

while i < len(test_case):

    details = test_cases[test_case[i]]

    name = details["name"]
    status = details["status"]

    if status == "Pass":
        passed += 1

    elif status == "Fail":
        failed += 1

    elif status == "Blocked":
        blocked += 1

    print(name, status)

    i += 1

total = len(test_cases)

pass_percentage = passed / total * 100

print("Passed:", passed)
print("Failed:", failed)
print("Blocked:", blocked)
print("Pass percentage:", pass_percentage)


'''
- Ask the user for username and password.
- Verify both credentials.
- Allow a maximum of three attempts.
- Display Login successful when credentials match.
- Display Account locked after three failed attempts.
'''


users = {
    "Nandha": "1234",
    "Kumar": "5678",
    "Arun": "9876",
    "David": "4321",
    "Sam": "1111"
}

attempts = 0

while attempts < 3:

    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in users and users[username] == password:

        print("Login successful")
        break

    else:

        attempts += 1

        print("Invalid credentials")
        print("Remaining attempts:", 3 - attempts)

if attempts == 3:
    print("Account locked")


"""
- Use a while loop.
- If systolic BP is 140 or higher → Flag for clinical review.
- Otherwise → No high systolic BP flag.
- Count flagged patients.
- Count unflagged patients.
- Print patient name and BP.
"""

patients = {
    101: {"name": "Patient A", "age": 65, "bp": 160},
    102: {"name": "Patient B", "age": 25, "bp": 120},
    103: {"name": "Patient C", "age": 55, "bp": 150},
    104: {"name": "Patient D", "age": 35, "bp": 110},
    105: {"name": "Patient E", "age": 70, "bp": 180}
}

patient_ids = list(patients.keys())

i = 0

flagged = 0
unflagged = 0

while i < len(patient_ids):

    patient_id = patient_ids[i]

    details = patients[patient_id]

    name = details["name"]
    bp = details["bp"]

    if bp >= 140:

        print(name, "Flag for clinical review")
        flagged += 1

    else:

        print(name, "No high systolic BP flag")
        unflagged += 1

    i += 1

print("\nPatient summary")

print("Flagged:", flagged)
print("Unflagged:", unflagged)
