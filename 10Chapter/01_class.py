class Employee:
    age="20" #This is a class attribute
    pursuing="BTech"

Gaurav=Employee()
Gaurav.name="Gaurav"#This is an instance attribute
print(Gaurav.name,Gaurav.age,Gaurav.pursuing)

ravi=Employee()
ravi.name="Ravi"#This is an instance attribute
print(ravi.name,ravi.age,ravi.pursuing)

#Here name is instance attribute and salary and language is class attribute as they directly belongs to the classs