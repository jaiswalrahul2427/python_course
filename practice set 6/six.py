#Write a program to calculate the grade of a student from his marks from the following scheme.
#90-100=>Ex
#80-90=A
#70-80=B
#60-70=C
#50-60=D
#<50=F

student_no=int(input("Enter the student no:"))

if(student_no >90 and student_no<100):
    print("Ex")
elif(student_no>80 and student_no<90):
  print("A")
elif(student_no>70 and student_no<80):
   print("B")
elif(student_no>60 and student_no<70):
   print("C")
elif(student_no>60 and student_no<70):
   print("D")

else:
   print("F")

 