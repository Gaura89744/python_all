#  Write a program to calculate the grade of a student from his marks from the
# following scheme:
# 90 – 100 => Ex
# 80 – 90 => A
# 70 – 80 => B
# 60 – 70 =>C
# 50 – 60 => D
# <50 => F
Hindi=int(input("Enter the marks for hindi"))
English=int(input("Enter the marks for English"))
Math=int(input("Enter the marks for math"))
total=(Hindi+English+Math)/3
if(90<total<=100):
    print("Excellent")
elif(total<=90):
    print("A")