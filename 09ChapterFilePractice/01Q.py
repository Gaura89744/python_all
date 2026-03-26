f=open("Poems.txt")
line=f.readline()
count=0
while(line!=""):
    if "Twinkle" in line:
        count=1
        break
    line=f.readline()
f.close()
if count==1:
    print("Yes Twinkle is present")
else:
    print("No Twinkle is not present")