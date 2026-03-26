class calculator:
    def __init__(self,n):
        self.n=n
    def square(self):
        print(f"Square of {self.n} is {self.n*self.n}")
    def squareRoot(self):
         print(f"SquareRoot of {self.n} is {self.n**1/2}")
    def cube(self):
        print(f"Cube of {self.n} is {self.n*self.n*self.n}")  
a=calculator(4)
a.cube()
a.square()
a.squareRoot()