# A spam comment is defined as a text containing following keywords:
# “Make a lot of money”, “buy now”, “subscribe this”, “click this”. Write a program
# to detect these spams.
p1="Make a lot of money"
p2="buy now"
p3="subscribe this"
p4="click this"
a=input("Enter the sentence")
if((p1 in a) or (p2 in a) or (p3 in a) or (p4 in a)):
    print("You are not spammed")
else:
    print("You are spammed")