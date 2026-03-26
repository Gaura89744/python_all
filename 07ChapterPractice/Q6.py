# Write a program to calculate the factorial of a given number using for loop.
n=int(input("Enter the number to calculate the factorial of the number : "))
fact=1
for i in range(2,n+1):
    fact*=i

print(f"Factorial of {n} is {fact}")