import os

# specify the directory you want to list
directory = "/"

# get list of files and directories
contents = os.listdir(directory)

# print each item
print(f"Contents of '{directory}':")
for item in contents:
    print(item)
