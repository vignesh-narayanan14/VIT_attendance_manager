courses=[]
print("*"*45)
print("VIT Attendance Manager")
print("*"*45)
n=int(input("Enter the number of subjects: "))
for i in range(n):
    name=input("Enter subject name:")
    theory_att=int(input("enter theory class attended:"))
    theory_total=int(input("enter total theory classes:"))
    practical_att=int(input("enter practical class attended:"))
    practical_total=int(input("enter total practical classes:"))
    courses.append({"name":name,"theory_att":theory_att,"theory_total":theory_total,"practical_att":practical_att,"practical_total":practical_total})
print("Data collected for:",len(courses),"subjects")

import math
def check_attendance(attended,total):
    if total==0:
       print("No classes conducted yet")
       return
    else:
        percentage = (attended/total)*100
        print(f"attendance percentage: {percentage:.2f}")
    if percentage < 75:
        needed = math.ceil((0.75*total - attended)/(0.25))
        print("You attended",attended,"out of",total,"classes.")
        print("You need to attend",needed,"more classes to reach 75%")
        
    else:
        bunkable=int((attended - 0.75*total)/0.75)
        print("You attended",attended,"out of",total,"classes.")
        print("You can bunk",bunkable,"more classes and still maintain 75% attendance")
print("*"*20,"Attendance Report","*"*20)
        
for course in courses:
    print(course["name"]+" theory")
    check_attendance(course["theory_att"],course["theory_total"])
    print(course["name"]+" practical")
    check_attendance(course["practical_att"],course["practical_total"])
