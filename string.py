"""with open(".txt","r")as file:
    data=file.readlines()
with open(".txt","w")as ofile:
    for i in range(0,len(data),2):
        print(data[i])
        oflie.write(data[i])"""

"""file=open(".txt","r")
li=[]
for i in file:
    li.append(i)

print(li)"""

"""import csv
file=open(".cs","r")
reader=csv.reader(file)
for row in reader:
    print(row)


import csv
with open(".csv","r")as file
reader=csv.reader(file)
for row in reader:
    print(row)

import csv
with open("csv",newline="")as file
d=DictReader(file)
print("name")
for row in d:
print(row['name'])"""



class Rectangle:
    def __init__(self,l,b):
        self.__l=l
        self.__b=b
    def area(self):
        return self.__l*self.__b
    def peri(self):
        return 2(self.l+self.b)
    def __gt__(self,other):
        return self.area()>other.area()
    def disp(self):
        print("length is:",str(self.l))
        print("breadth is:",str(self.b))
r1=Rectangle(2,4)
r2=Rectangle(3,6)
print(r1.area())
print(r2.area())
if r2>r1:
    print("r2 has big")
