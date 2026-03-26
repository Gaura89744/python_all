a='Gaurav'
b="Gaurav"
c='''Gaurav'''
print(a)
print(b)
print(c)

#String Slicing
char=a[3]
char1=a[-3]   #-1,-2,-3 it is start from back and easy way to find char on it place is to make positive the index value
char2=a[-6:]
print(char)
print(char2)

#Substring of string
p=a[1:3]   #It will print including 1 index and till 3 index excluding index 3
p1=a[-3:-1]
print(p)
print(p1)

m=a[:3] #it will consider as a[0:3]
k=a[2:] #it will consider as a[2:6]
#Slicing with skiping value
l=a[0:5:2]
print(m)
print(k)
print(l)