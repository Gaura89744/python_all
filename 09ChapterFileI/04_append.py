st="This line is used for append in file"
f=open("file.txt","w")  #If i do this it will replace the current text with this st text for adding we use append(a)
f.write(st)
f.close()


f=open("file.txt","a")
f.write(st)
f.close()