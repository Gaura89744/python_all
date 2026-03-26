#Here is to check that if we change the self to slf or any other name
from random import randint

class Train:
    def __init__(slf,trainno):
        slf.trainno=trainno
    def book(slf,fro,to):
        print(f"Train is booked in train no {slf.trainno} from {fro} to {to}")
    def getStatus(self):
        print(f"Train no {self.trainno} is running on right time")
    def getFare(self,fro,to):
        print(f"Ticket fare in train no. {self.trainno} from {fro} to {to} is {randint(222,5555)}")


train=Train(12242)
train.book("Dehradun","Prayagraj")
train.getStatus()
train.getFare("Dehradun","Prayagraj")

#There is no change in output so we can use it