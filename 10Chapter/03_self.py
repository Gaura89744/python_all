class Employee:
    name="Garuda"
    age="46"
    def getInfo(self):
      print(f"Age of garuda is {self.age}")
    @staticmethod   #By using this we do not need to give argument to greet function
    def greet():
       print("Good Morning, Sir")
garuda=Employee()

print(garuda.name,garuda.age)
garuda.greet()
garuda.getInfo()#it is Employee.getInfo(garuda) that is why it ask for argument
# Employee.getInfo(garuda) same output