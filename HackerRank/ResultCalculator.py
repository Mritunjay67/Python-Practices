student=str(input("Enter a name of Student"))
m1=int(input("Enter a 1 subjects Marks"))
m2=int(input("Enter a 2 subjects Marks"))
m3=int(input("Enter a 3 subjects Marks"))
m4=int(input("Enter a 4 subjects Marks"))
m5=int(input("Enter a 5 subjects Marks"))
marks=m1+m2+m3+m4+m5
print("totalmarks=",marks)
per=(marks/500)*100
print("Percentage:",per)

if 90<=per:
    print("Grade: A")
elif 80<=per:
    print("Grade: B")
elif 70<=per:
    print("Grade: C")
elif 60<=per:
    print("Grade: D")
else :
    print("Fail")