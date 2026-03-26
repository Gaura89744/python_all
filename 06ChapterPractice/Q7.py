# Write a program to find out whether a given post is talking about “Gaurav” or not.
post=input("Enter your post here")
if('Gaurav'.lower() in post.lower()):
    print("Given post is talking about Gaurav")
else:
    print("Given post is not talking about Gaurav")