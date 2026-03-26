class Employee:
    name="Garuda"
    age="46"

    def __init__(self,name,age):  #Dunder method which is automatically called
       self.name=name
       self.age=age
    
    def getInfo(self):
      print(f"Age of garuda is {self.age}")
    
    @staticmethod   #By using this we do not need to give argument to greet function
    
    def greet():
       print("Good Morning, Sir")

garuda=Employee("jtut",48)

print(garuda.name,garuda.age)

garuda.greet()

garuda.getInfo()#it is Employee.getInfo(garuda) that is why it ask for argument
# Employee.getInfo(garuda) same output
# ffas=Employee()  #required to give two arguments age and name
# print(ffas.age)