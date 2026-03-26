'''l1=[]
math=input("Enter maths marks")  #If print like this it will not short the list because it will take the all marks as string
l1.append(math)
english=input("Enter english marks")
l1.append(english)
physics=input("Enter physics marks")
l1.append(physics)
l1.sort()
print(l1)'''


l1=[]
math=int(input("Enter maths marks"))  #If print like this it will not short the list because it will take the all marks as string
l1.append(math)
english=int(input("Enter english marks"))
l1.append(english)
physics=int(input("Enter physics marks"))
l1.append(physics)
l1.sort()
print(l1)