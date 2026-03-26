with open("this.txt","r") as f:
    content=f.read()
with open("thisCopy.txt","r") as f:
    content2=f.read()
if(content==content2):
    print("Both file has same content")
else:
    print("Not same content")
