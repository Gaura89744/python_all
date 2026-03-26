def GoodDay(name,ending="Thankyou"):#ending is defaultly thankyou if we do not call this in function then no error will occur 
    print("Welcome to the team "+name)
    
GoodDay("goku")#second argument has defaultly given


def GoodDay(name,ending):#ending is  required to call through function
    print(f"Welcome to the team {name}")
    
GoodDay("goku")#both arguments are required