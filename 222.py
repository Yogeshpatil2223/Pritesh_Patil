'''name = "madhav"
d=[]
print(name)
print(type(name))
print(id(name))
print("Hello %s "%(name))


for x in range(len(name)):
        for y in range(x+1,len(name)+1):
            d.append(name[x:y])
        
print(d)
        
print(len(name))
print(name.upper())'''

'''word = "  Hello Madhav is great  "
print(len(word))
print(word.upper())
print(word.lower())
print(word.count('M'))
print(word.find('e'))
print(word.split())
print(word.replace("Madhav","Yogesh"))
print(word.title())
print(word.strip())
yo = ("Yogesh" ,"Is","Great")
print(" ".join(yo))
'''
from abc import ABC, abstractmethod

'''class Age(ABC):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @abstractmethod
    def display(self):
        pass

class Person(Age):
    def display(self):
        if self.age > 18:
            print("Eligible For the vote:", self.age)
        else:
            print("Not Eligible:", self.age)

class Details(Age):
    def display(self):
        print("Name:", self.name)  
        print("Age :", self.age) 


name = input("Enter a Name: ")            
age = int(input("Enter an Age: "))

print("\n1. Check voting eligibility\n2. Show details")
choice = int(input("Enter your choice (1 or 2): "))

if choice == 1:
    obj = Person(name, age)
elif choice == 2:
    obj = Details(name, age)
else:
    print("Invalid choice")
    exit()


obj.display()'''

'''
class A:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    def get_name(self):
        print("Name:", self.__name)
        print("Age:", self.__age)

    def set_name(self, name, age):
        self.__name = name
        self.__age = age


c = A("Yogesh", 20)


c.get_name()


c.set_name("Aniket", 23)


c.get_name()
'''
'''

class A:
    def show(self):
        print("My name is Yogesh :")

class B(A):
    def show(self):
        super().show()
        print("I learning Data Science course in Codenera Pune :") 


obj=B()
obj.show()    '''           


'''b="Banana"
d=dict()
for char in b:
    if char in d:
        d[char]+=1
    else:
        d[char]=1

print(d)        
    '''


'''from collections import defaultdict
l = ['bat', 'earth', 'tab', 'ent', 'heart', 'net', 'ten']
anagrams = defaultdict(list)
for char in l:
    key=' '.join(sorted(char))
    anagrams[key].append(char)


for word in anagrams.values():
    if len(word) > 1:
        print(word)
   '''
'''
s = "a10b3c2"
i=0
while i < len(s):
    char=s[i]
    i+=1
    n=""

    while i < len(s) and s[i].isdigit():
        n+=s[i]
        i+=1

    result=char*int(n)
    print(result,end="")''' 

'''for j in range(5, 0):
    for i in range(j-1):
        pass

rows = 5
for i in range(0, rows+1,):
    print(i * "* ")

rows = 5
for i in range(rows-1, 0, -1):
    print(i * "* ")'''

       



 
'''
l = "aaaaaaaaaabbbcc"
i = 0

while i < len(l):
    char = l[i]
    count = 0

    while i < len(l) and l[i] == char:
        count += 1
        i += 1

    print(f"{char}{count}",end="")
'''


'''l = "aaaaaaaaaabbbcc"
i=0
while i < len(l):
    char=l[i]
    count=0

    while i < len(l) and l[i] == char:
        count+=1
        i+=1
    print(f"{char}{count}",end="") '''   


'''
from random import randint

nums = randint(1, 10)
i = 0
attempts = 3  

while i < attempts:
    num = int(input("Enter a number between 1 and 10: "))
    
    if num == nums:
        print("Good choice! You guessed it.")
        break
    else:
        print("Wrong choice.")
    
    i += 1

if i == attempts:
    print("Time is over. The correct number was", nums)
'''



'''from abc import ABC,abstractmethod

class Nikhil(ABC):
    @abstractmethod
    def area(self):
        pass
    def __init__(self,name,clas):
        self.name=name
        self.clas=clas

class Pritesh(Nikhil):
    def area(self):
        print("Name",self.name)   
        print("Class",self.clas)   
       
obj=Pritesh("Yogesh",21)
obj.area()'''


'''class S:
    def area(self):
        print("Dog is Braking :")


class V(S):
    def area(self):
        super().area()
        print("Cat speak mau")

obj=V()
obj.area()'''

'''row=5
for i in range(5,0,-1):
    for j in range(i+1):
        print("*",end=" ")
    print()    
        '''
'''
rows = 5
for i in range(rows):
    print(" " * i + "*" * (rows - i))
'''
import pandas as pd





