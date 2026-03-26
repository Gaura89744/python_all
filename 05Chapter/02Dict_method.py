d={}  #This is empty dictionary 

a={"name":"harry",
"from":"india",
"marks":[92,98,96]}
print(a.items())#It will show all dict items
print(a.keys())
print(a.values())
a.update({"name":"Gaurav"})
a.update({"Rohan":"13"})  #Rohan is not in the dict so by this it will automatically inserted in the dict a
print(a)
print(a.get("from"))
print(a["from"])  #Both method is use to get the value by using key
 
 #there is not key value such as from1
print(a.get("from1"))  #by using this will get **None**
#print(a["from1"])    #by using this will get error