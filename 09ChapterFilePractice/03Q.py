#Write a program of table from 2 to 20 for 12 years old students
def generateTable(n):
    table=""
    for i in range(1,11):
      table+=f"{n}X{i}={n*i}\n"
    with open(f"tables/table_{n}","w") as f:
       f.write(table)

for i in range(2,21):
   generateTable(i)