class Demo:
    a=4

o=Demo()
print(o.a)#Print the class attribute because instance attribute is not present

o.a=8#Instance attribute is present 
print(o.a)#It will print the instance attribute because instance attribute is present

print(Demo.a)