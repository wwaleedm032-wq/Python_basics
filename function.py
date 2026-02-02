#def great(name,fname):
 #   print("Hello to group",name,fname)
#great("Abid","Ali")

def calc(a,b,op):
    if op =="+":
        return a + b
    elif op == "-":
        return a-b
    elif op == "*":
        return a*b
    elif op == "/":
        return a / b
    else:
        print("Invalid opertaor")
print("")
#num1 = input("*")
x=int(input("num 1:"))
y=int(input("num 2:"))
op = input("Enter operator (+, -, *, /): ")
r = calc(x,y,op)
print(r)
# num=int(input("enter a number:"))
# if num %2==0:
#     print("even number")
# else:
#     print("odd number")