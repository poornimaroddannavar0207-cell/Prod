
name = input("Enter Customer Name: ")
mobile = input("Enter Mobile Number: ")
product = input("Enter Product Name: ")

days = int(input("Enter Days Since Delivery: "))

if days <= 7 and days >= 0:
    print("Eligible for Return")
else:
    print("Not Eligible for Return")
