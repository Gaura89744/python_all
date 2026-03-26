# 1. Write a program to find the greatest of four numbers entered by the user.
a=int(input("Enter the number"))
b=int(input("Enter the number"))
c=int(input("Enter the number"))
d=int(input("Enter the number"))
if(a>b and a>c and a>d):
    print("Greatest number is a",a)
elif(b>a and b>c and b>d):
    print("Greatest number is b",b)
elif(c>a and c>b and c>d):
    print("Greatese element is c",c)
else:
    print("Greatest number is d",d)