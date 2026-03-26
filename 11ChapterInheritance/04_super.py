
class Employee:
    
    # Constructor of Employee class
    # This runs automatically when an Employee object is created
    def __init__(self) -> None:
        print("Constructor of Employee")

    # Class attribute of Employee
    a = 1


# Child class inheriting from Employee
class Programmer(Employee):

    # Constructor of Programmer class
    # This runs when a Programmer object is created
    def __init__(self) -> None:
        print("Constructor of Programmer")

    # Class attribute of Programmer
    b = 2


# Child class inheriting from Programmer
# (which already inherits from Employee)
class Manager(Programmer):
     def __init__(self):
         super().__init__()
         print("Constructor of Manager")
    # Class attribute of Manager
     c = 3


# -----------------------------------------
# Creating object of Employee
# -----------------------------------------
o = Employee()          # Calls Employee constructor
print(o.a)              # Accessing attribute 'a' from Employee class

# print(o.b)            # ❌ Error because Employee does NOT have attribute b


# -----------------------------------------
# Creating object of Programmer
# -----------------------------------------
o = Programmer()        # Calls Programmer constructor
print(o.a, o.b)         # 'a' comes from Employee, 'b' from Programmer


# -----------------------------------------
# Creating object of Manager
# -----------------------------------------
o = Manager()           # No constructor in Manager → uses Programmer constructor
print(o.a, o.b, o.c)    # a from Employee, b from Programmer, c from Manager