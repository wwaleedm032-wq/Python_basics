# x=9
# if x > 5:
#     print("hello")
# try:
#     print("hello")
# except:
#     print("word")
# try:
#     num=int(input("enter a num :"))
#     print(100/num)
# except ZeroDivisionError:
#     print("user enter 0 ")
# except ValueError:
#     print("invalid input")
try:
    num=int(input("enter a num :"))
    print(num*2)
except:
    print("in valid input")
else:
    print("program run succesfully")
finally:
    print("some think went wrong")
    #research on student manegment system