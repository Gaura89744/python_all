with open("file1.txt","r") as f:
    countline=1
    for line in f:    #Here line automatically use as f.readline()
        if "python" in line:
            print(f"python present in line no :{countline}")
            countline += 1
    
