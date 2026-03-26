# Write a program using functions to find greatest of three numbers
a=int(input("Enter the first number"))
b=int(input("Enter the second number"))
c=int(input("Enter the third number"))
if(a>b and a>c):
    print("Greatest number is a :",a)
elif(b>a and b>c):
    print("Greatest number is b :",b)
else:
    print("Greatest number is c :",c)