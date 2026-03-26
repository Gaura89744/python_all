class Employee:
    company="ITC"
    name="Gaurav"
    def show(self):
        print(f"The name is {self.name} and the company is {self.company}")
class Coder:
    language="python"
    def printlanguage(self):
        print(f"{self.name} is good with {self.language} language")
class programmer(Employee,Coder):
    def showLanguage(self):
        print(f"The name is {self.company} and the he is good with {self.language} language")
a=Employee()
b=programmer()
b.show()
b.printlanguage()
b.showLanguage()