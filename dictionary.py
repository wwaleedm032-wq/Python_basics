student ={
    
}
# print(student["age"])
# print(student["roll_no"])
# print(student["name"])
name = input("Enter your name! ")
roll_no = int(input("Enter your roll no! "))
marks = int(input("Enter your marks! "))
grade = input("Enter your grade! ")
student["name"]=name
student["roll_no"]=roll_no
student["marks"]=marks
student["grade"]=grade
# del student["roll_no"]
for key,value in student.items():
 print(key,":",value)
