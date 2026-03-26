f=open("file.txt")#file is open to perform on
print(f.read()) #file is read and will print
#f.close()  #file closed..if we not write this line the program will execute properly but file not be closed

#Now we use with method. This will automatically close the file
with open("file.txt") as g:
    print(g.read())
print(g.read()) #it will not print because this file has automatically closed
print(f.read()) #it will work but will not print anything because Python reads the entire file from start to end.📌 A file has an internal cursor (file pointer).