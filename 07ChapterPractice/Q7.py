# Write a program to print the following star pattern.
#  *
# ***
# *****
n=int(input("Enter the number : "))
for i in range(1,n+1):
    print(" "*(n-i),end="")#end says do not go to the nextLine 
    print("*"*(2*i-1),end="")
    print() #print always contains the next line and we can also use it like print("\n")