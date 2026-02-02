# #[for write a file]
# # file = open("file.txt","w")#r for read w for write a for append x for new file
# # file.write("ahmad\n")
# # file.write("waleed")
# # file.close()
# # for read file
# # file = open("file.txt","r")
# # content = file.read()
# # print(content)
# # file.close()
# #[ for read line by line]
# # file = open("file.txt","r")
# # for line in file:
# #     print(line)
# # file.close()
# # [for append content]
# # file = open("file.txt","a")
# # file.write("\nloream 2")
# # file.close()
# # for input from user using" with"
# with open("file.txt","a") as file:
#     name=input("enter your name ")
#     num=input("enter your number ")
#     file.write(name + "-" + num + "\n")
#     file.close()
file=open("file.txt","r")
content=file.read()
print(content)
file.close()