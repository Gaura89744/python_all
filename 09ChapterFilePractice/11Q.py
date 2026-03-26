with open("old.txt","r") as f:
    content=f.read()
with open("Rename_file_of_old.txt","w") as f:
    f.write(content)

