#without return
def greeting(name,ending):
    print("Welcome, "+name)
    print(ending)
greeting("Gaurav","Thankyou")
#with return
def greeting(name,ending):
    print("Welcome, "+name)
    print(ending)
    return "return"
a=greeting("Gaurav","Thankyou")
print(a)