s={1,5,32,64,5,5,5,"Harry"}

print(s)
s.add(566) 
print(s)

print(len(s))  #it will not consider same element if it has occured
s.remove(32)    #set is mutuble
print(s)
print(s.pop())
s.pop()     #it will delete arbitrary element(first element) and also return the value of this element 
print(s)

#s.clear() #empties the set s 
print(s)

a=s.union({8,11})  #only s.union will not do anything because it returns new set with the union of two sets
print(a)

b=s.intersection({8,11}) #same for this
print(b)    #it will give output set() because it is empty there is no common element 