with open("file1.txt","r") as f:
    content=f.read()
if("python" in content):
    print("Yes, Python is present in the paragraph")
else:
    print("No, Python is not present in the paragraph")
