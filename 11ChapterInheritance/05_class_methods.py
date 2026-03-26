class Employee:
    # Class attribute (shared by all objects of the class)
    a = 1

    # Class method
    # 'cls' refers to the class itself (Employee), not the object
    @classmethod
    def show(cls):
        print(f"The value of class attribute 'a' is: {cls.a}")


# Create an object of Employee
e = Employee()

# Creating an instance attribute 'a'
# This overrides the class attribute for this object only
e.a = 4
print(e.a)        # Prints instance attribute (4)

# Changing instance attribute again
e.a = 45

# Calling class method
# It accesses the class attribute, not the instance attribute
e.show()

# Accessing class attribute directly using class name
print(Employee.a)