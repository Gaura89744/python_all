class Programmer:
    Company="Microsoft"
    def __init__(self,name,salary,age):
        self.name=name
        self.salary=salary
        self.age=age

moksh=Programmer("moksh",2200000,29)
print(moksh.name,moksh.Company,moksh.salary,moksh.age)
rohan=Programmer("Rohan",230000,35)
print(rohan.name,rohan.Company,rohan.salary,rohan.age)