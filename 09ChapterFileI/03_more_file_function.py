f=open("myfile.txt")
line=f.readline()
print(line,type(line)) #It will print the first line and type which is  <class 'str'>
line2=f.readline()
print(line2,type(line)) #It will print the second line and type 
f.close()

#For print all line at a time we use readlines() and type of lines become <class 'list'>
f=open("myfile.txt")
lines=f.readlines()
print(lines,type(lines))
f.close()

#What if it print all line without writting longer code
f=open("myfile.txt")
line=f.readline()
while(line!=""):  #this line will print all the line till all lines completed
    print(line)
    line=f.readline()
f.close()