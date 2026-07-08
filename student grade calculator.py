print("STUDENT REPORT CARD")

name = input("Enter Student name : ")
print(f"Name : { name}")

tamil = int(input("Enter Tamil Mark: "))
english = int(input("Enter English Mark: "))
maths = int(input("Enter Maths Mark: "))
science = int(input("Enter Science Mark: "))
social = int(input("Enter Social Science Mark: "))


print(f"Tamil mark : {tamil}")
print(f"English mark : {english}")
print(f"Maths mark : {maths}")
print(f"Science mark : {science}")
print(f"Social Science mark : {social}")

total = tamil + english + maths + science + social
print(f"Total mark : {total}")

average = total / 5
print(f"Average mark : {average}")

percentage = (total / 500) * 100
print(f"Percentage : {percentage:.2f}%")
if percentage >= 90:
    print("Grade : A+")  
elif percentage >= 80:
    print("Grade : A")  
elif percentage >= 70:
    print("Grade : B")  
elif percentage >= 60:      
    print("Grade : C")
elif percentage >= 50:
    print("Grade : D")  
else:   
    print("Grade : F")

if tamil < 35 or english < 35 or maths < 35 or science < 35 or social < 35:
    print("Result : FAIL")
else:
    print("Result : PASS")

