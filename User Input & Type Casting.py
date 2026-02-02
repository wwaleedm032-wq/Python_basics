# name = input("Enter your name: ")
# print("Welcome", name)
# a = input("Enter first number: ")
# b = input("Enter second number: ")
# print(a + b)
# int() 
# float() → convert to decimal
# str() → convert to string
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))

# # print("Sum =", a + b)
# age = int(input("Enter your age: "))
# print("Next year you will be", age + 1)
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Sum =", a + b)
except ValueError:
    print("Please enter valid numbers only.")
# price = float(input("Enter price: "))
# quantity = int(input("Enter quantity: "))

# total = price * quantity
# print("Total bill =", total)
# obtained = int(input("Enter obtained marks: "))
# total = int(input("Enter total marks: "))

# percentage = (obtained / total) * 100
# print("Percentage =", percentage)
# age = int(input("Enter your age: "))

# if age >= 18:
#     print("Eligible")
# else:
#     print("Not eligible")
# a, b,c = map(int, input("Enter two numbers: ").split())
# print("Sum =", a + b + c )