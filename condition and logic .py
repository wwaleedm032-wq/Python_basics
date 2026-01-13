
print("Age to vote is 18 or above")
while(True):
    age=int(input("Enter your age: "))
    citizen = input("Enter your citizenship: ")
    citizen.capitalize()
    if(age>=18 and citizen =="pakistan"):
        print("your Eligible to vote")
    else:
        print(f"since your age is {age} and your citizenship is {citizen} so you are not eligible to vote ")

while(True):
    name = input("Enter Your name: ")
    marks = int(input("Enter your marks:"))
    if(marks >= 33):
        print(f" Hurrah Mr {name} you have qualified: ")
    else:
        print(f" Mr {name} you could not qualify: ")