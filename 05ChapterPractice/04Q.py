s = set()
s.add(20)
s.add(20.0)
s.add('20') 
print(len(s))   #it will print 2 because it consider 20 and '20' same

#o5Q
s={}
print(type(s))  #it is dict not set