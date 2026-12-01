'''
This exercise consists of for, while, if and else condition.
'''

'''
1. Outer `for` loop runs from 1 to 5.
2. Inner `while` loop runs from 1 to 5.
3. Calculate the sum of both numbers.
4. If the sum is greater than 5:
   - If the sum is divisible by 2, print `Valid Combination`.
   - Else, print `Invalid Combination`.
5. Else, print `Sum Below 5`.
'''

for outer in range(1, 6):
    i = 1
    while i < 6:
        i += 1
        total = outer + i
        if total > 5:
            if total % 2 == 0:
                print(outer, i , "Valid combination")
            else:
                print(outer, i, "Invalid combination")
        else:
            print(outer, i, "Sum below 5")


'''
1. Outer `for` loop runs from 1 to 5.
2. Inner `while` loop runs from 1 to 5.
3. Calculate the product of both numbers.
4. If the product is greater than 10:
   - If the product is even, print `Large Even Number`.
   - Else, print `Large Odd Number`.
5. Else, print `Product Below 10`.
'''
for outer in range(1, 6):
    i = 1
    while i < 6:
        product = i * outer

        if product > 10:
            if product % 2 == 0:
                print(product, "Large Even number")

            else:
                print(product, "Large odd number")

        else:
            print(product, "The product below 10")

        i += 1

'''
1. Outer `for` loop runs from 2 to 6.
2. Inner `while` loop runs from 1 to 5.
3. Calculate the multiplication result.
4. If the result is greater than 15:
   - If the result is divisible by 5, print `Perfect Multiple`.
   - Else, print `Other Multiple`.
5. Else, print `Result Below 15`.
'''
for outer in range(2, 7):
    i = 1
    while i < 6:
        multiplication = outer * i
        if multiplication >= 15:
            if multiplication % 5 == 0:
                print(multiplication, "Perfect Multiple")

            else:
                print(multiplication, "Other Multiple")
        else:
            print(multiplication, "Result Below 15")

        i += 1

'''
1. Outer `for` loop runs from 1 to 5.
2. Inner `while` loop runs from 1 to 5.
3. Compare both numbers.
4. If the outer number is greater than the inner number:
   - If the difference is even, print `Greater Even Difference`.
   - Else, print `Greater Odd Difference`.
5. Else, print `Outer Number Not Greater`.
'''
for outer in range(1, 6):
    i = 1

    while i < 6:
        if outer > i:
            difference = outer - i

            if difference % 2 == 0:
                print(outer, i, "Greater Even Difference")
            else:
                print(outer, i, "Greater Odd Difference")
        else:
            print(outer, i, "Outer Number Not Greater")

        i += 1

'''
1. Outer `for` loop runs from 1 to 5.
2. Inner `while` loop runs from 1 to 5.
3. Check whether the outer number is divisible by the inner number.
4. If it is divisible:
   - If both numbers are equal, print `Equal Numbers`.
   - Else, print `Divisible Combination`.
5. Else, print `Not Divisible`.
'''
for outer in range(1, 6):
    i = 1

    while i < 6:
        divide = outer % i

        if divide == 0:
            if outer == i:
                print(outer, i, "Equal Numbers")
            else:
                print(outer, i, "Divisible Combination")
        else:
            print(outer, i, "Not Divisible")

        i += 1

'''
1. Outer `for` loop runs from 1 to 5.
2. Inner `while` loop runs from 1 to 5.
3. Calculate the sum of the squares of both numbers.
4. If the sum is greater than 20:
   - If the sum is divisible by 2, print `Even Square Sum`.
   - Else, print `Odd Square Sum`.
5. Else, print `Square Sum Below 20`.
'''
for outer in range(1, 6):
    i = 1
    while i < 6:
        squares = (outer * outer) + (i * i)
        if squares > 20:
            if squares % 2 == 0:
                print("Even Square Sum")

            else:
                print("Odd Square Sum")
        else:
            print("Square sum below 20")
        i += 1

'''
1. Outer `for` loop runs from employee 1 to employee 5.
2. Inner `while` loop runs from 1 to 3.
3. Calculate the salary using `employee number × attempt number × 5000`.
4. If the salary is greater than ₹15,000:
   - If the salary is divisible by 10,000, print `Bonus Eligible`.
   - Else, print `Normal Salary`.
5. Else, print `Salary Below Limit`.
'''

emp_1 = int(input("Employee Range_1: "))
emp_2 = int(input("Employee Range_2: "))

for outer in range(emp_1, emp_2 + 1):
    i = 1

    while i <= 3:
        salary = outer * i * 5000

        if salary > 15000:
            if salary % 10000 == 0:
                print(outer, i, salary, "Bonus Eligible")
            else:
                print(outer, i, salary, "Normal Salary")
        else:
            print(outer, i, salary, "Salary Below Limit")

        i += 1

'''
1. Outer `for` loop runs from 1 to 5.
2. Inner `while` loop runs from 1 to 5.
3. Calculate the difference between both numbers.
4. If the difference is greater than zero:
   - If the difference is divisible by 2, print `Positive Even Difference`.
   - Else, print `Positive Odd Difference`.
5. Else:
   - If the difference is zero, print `Both Numbers Equal`.
   - Else, print `Negative Difference`.
'''

for outer in range(1, 6):
    i = 1
    while i < 6:
        difference = outer - i
        if difference > 0:
            if difference % 2 == 0:
                print("Positive Even Difference")

            else:
                print("Positive odd Difference")
        else:
            if difference == 0:
                print("Both Numbers equal")

            else:
                print("Negative Difference")

        i += 1

'''
1. Outer `for` loop runs from user 1 to user 5.
2. Inner `while` loop allows a maximum of 3 login attempts.
3. If the attempt number matches the user number:
   - Print `Login Successful`.
   - Stop the inner loop.
4. Else:
   - Print `Invalid Password`.
   - Continue to the next attempt.
5. If all three attempts fail, print `Account Locked`.
'''
for outer in range(1, 6):
    i = 1
    while i < 4:

        if outer == i:
            print("Login Successful")
            break
        else:
            print("Invalid Password")
            i += 1
    else:
        print("Account Locked")

'''
1. Outer `for` loop runs from 2 to 10.
2. Inner `while` loop checks divisors starting from 2 up to the outer number minus 1.
3. If the outer number is divisible by the inner number:
   - Set the prime status to `False`.
   - Stop the inner loop.
4. Else, continue checking the next divisor.
5. After the inner loop:
   - If the prime status is `True`, print `Prime Number`.
   - Else, print `Not a Prime Number`.
'''

for outer in range(2, 11):
    i = 2
    prime_status = True

    while i < outer:
        if outer % i == 0:
            prime_status = False
            break
        else:
            i += 1

    if prime_status == True:
        print(outer, "Prime Number")
    else:
        print(outer, "Not a Prime Number")












