# . Write a program to greet all the person names stored in a list ‘l’ and which starts
# with S.
# l = ["Harry", "Soham", "Sachin", "Rahul"]
l = ["Harry", "Soham", "Sachin", "Rahul"]
for item in l:
    if("S".lower() in item.lower()):
        print(f"Good Morning {item}")
