#Task 1 – Safe Division Utility
#---------------------------------------------

try:
    num = int(input("Enter numerator: "))
    den = int(input("Enter denominator: "))

    result = num / den

except ValueError:
    print("Error: Please enter a valid number.")

except ZeroDivisionError:
    print("Error: Denominator cannot be zero.")

else:
    print("Result:", result)

finally:
    print("Operation Complete")
    

#----------------------------------------------
#Task 2 – Bill Calculator with Error Handling
#-------------------------------------------------

prices = [120, 350, 'abc', 500, -200, 800]

total = 0

for price in prices:
    try:
        if not isinstance(price, (int, float)):
            raise TypeError("Not a number")

        if price < 0:
            raise ValueError("Negative price not allowed")

        total += price
        print("Running Total:", total)

    except TypeError:
        print("Skipping invalid item:", price)

    except ValueError as e:
        print("Skipping item:", e)
        
#-----------------------------------------------------------
#Task 3 – Custom Exception: Age Validator
#-----------------------------------------------------------

def check_age(age):
    if age < 1 or age > 120:
        raise ValueError("Age must be between 1 and 120")
    else:
        print("Valid age:", age)

try:
    age = int(input("Enter your age: "))
    check_age(age)

except ValueError as e:
    print("Error:", e)
    
    
#-------------------------------------------------
#Task 4 – File Reader with Exception Handling
#-------------------------------------------------------

filename = input("Enter filename: ")

try:
    file = open(filename, "r")

    print("First 3 lines of the file:")

    for i in range(3):
        print(file.readline())

    file.close()

except FileNotFoundError:
    print("Error: File not found.")

except PermissionError:
    print("Error: Permission denied.")

finally:
    print("File operation attempted.")
    
    
#--------------------------------------------------------
#Task 5 – Mini Program: Safe Shopping Cart
#---------------------------------------------------------

cart = []

while True:
    item = input("Enter price (or 'q' to quit): ")

    if item == 'q':
        break

    try:
        price = float(item)

        if price < 0:
            raise ValueError("Price cannot be negative")

        cart.append(price)

    except ValueError:
        print("Invalid price entered")

print("Total items:", len(cart))
print("Total bill:", sum(cart))