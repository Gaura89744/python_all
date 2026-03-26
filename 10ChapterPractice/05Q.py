from random import randint

class Train:
    def __init__(self,trainno):
        self.trainno=trainno
    def book(self,fro,to):
        print(f"Train is booked in train no {self.trainno} from {fro} to {to}")
    def getStatus(self):
        print(f"Train no {self.trainno} is running on right time")
    def getFare(self,fro,to):
        print(f"Ticket fare in train no. {self.trainno} from {fro} to {to} is {randint(222,5555)}")


train=Train(12242)
train.book("Dehradun","Prayagraj")
train.getStatus()
train.getFare("Dehradun","Prayagraj")