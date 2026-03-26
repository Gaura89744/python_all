# Repeat program 4 for a list of such words to be censored.
words=["file","is","because"]
with open("file.txt","r") as f:
    content = f.read()

for word in words:
    #contentnew=content.replace(word,"#"*len(word)) #content always have original content so only change saved by contentnew is last word of list change
    content = content.replace(word,"#"*len(word))
with open("file.txt","w") as f:
    f.write(content)