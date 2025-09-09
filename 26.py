# Wap to print the list of first 10 prime nos

'''p=[]
n=2
while len(p) < 10:
    flag=True
    for x in range(2,n):
        if n % x == 0:
            flag = False
            break
    if flag == True :
            p.append(n)
    n+=1

print("List of ten number ",p)'''



'''
p="Banana"
d=dict()
for x in p:
    if x in d:
        d[x]+=1
    else:
        d[x]=1
   
print(d)   ''' 


''''class Demo:
    def __init__(Yog, name):
        Yog.name = name

    def show(Yog):
        print("Name is:", Yog.name)

obj = Demo("Yogesh")
obj.show()'''



# Find the Second Largest Number in a List


'''numbers = [12, 45, 67, 89, 45]

max_num = numbers[0]
for num in numbers:
    if num > max_num:
        max_num = num


second_max = None
for num in numbers:
    if num != max_num:
        if second_max is None or num > second_max:
            second_max = num

print("Second largest number is:", second_max)'''

'''

num=int(input("Enter a Number :"))
rev=0
temp=num
while num != 0:
    d=num%10
    rev=rev*10+d
    num=num//10

if rev == temp :
    print("Paildrome Number ")
else:
    print("Not Paildrome Number")    '''
'''
num=input("Enter a number :")
l=len(num)
num=int(num)
temp=num
arm=0
while num != 0:
    digit=num%10
    arm=arm+digit**l
    num=num//10

if arm == temp:
    print("Armstrong Number ")
else:
    print("Not Armstrong Number :")    '''

# Count the number of vowels and consonants in a string

'''num=input("Enter a Name :")
vowel="aeiouAEIOU"
cout=0
constant=0
for char in num:
    if char.isalpha():
        if char in vowel:
            cout+=1
        else:
            constant+=1
    
print("Vowel In letter :",cout)    
print("Constant in name :",constant)


'''


# Write a class Person with name and age. Create a subclass Teacher that adds subject and a method show_teacher_details().

'''class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

class Teacher(Person):
    def __init__(self, name, age,sub):
        super().__init__(name,age)
        self.sub=sub


    def show(self):
        print("name Of Teacher :",self.name)
        print("Age of teacher :",self.age)
        print("Subject of teacher:",self.sub)


obj=Teacher("Yogesh",21,"Python")
obj.show()'''

                

'''for i in range(1, 6):        # Outer loop (table numbers)
    for j in range(1, 11):   # Inner loop (1 to 10)
        print(i * j, end="\t")
    print()
'''
'''rows=5
for i in range(1,rows+1):
    for j in range(i):
        print("*",end=" ")
    print()
        '''

#Print multiplication tables from 1 to 10 using nested loops.
'''for i in range(1,10):
    for j in range(1,10):
        print(i*j,end=" ")
    print()  '''  

'''Input: 4  
Output:
****  
*  *  
*  *  
****  '''
'''rows=5
for i in range(1,rows+1):
    for j in range(1,rows+1):
        if i==1 or i==rows or j==1 or j==rows:
            print("*",end="")
        else:
            print(" ",end="")
    print()'''

'''l=[1, 2, 2, 3, 4, 4, 5]
uniq=[]
for x in l:
    if x not in uniq:
        uniq.append(x)
        
print(uniq)'''

# Input: 1 to 30
# Output: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
'''num=int(input("Enter a number :"))
l=[]
for x in range(2,num+1):
    for y in range(2,x):
        if x % y == 0:
            break
    else:
        l.append(x)
print(l)    

'''

#Count the Number of Vowels in a String

# Input: "hello world"
# Output: 3

'''num=" hello world"
vowel="aeiouAEIOU"
count=0
for x in num:
    if x in vowel:
        count+=1
print("The Vowel in ",count)     '''

# Input: "hello"
# Output: {'h':1, 'e':1, 'l':2, 'o':1}

'''l="hello"
d=dict()
for x in l:
    if x in d:
        d[x]+=1
    else:
        d[x]=1
print(d)        '''

#1. Find the First Non-Repeating Character in a String

# Input: "aabbcddee"
# Output: 'c'

'''l="aabbcddee"
u=dict()
for x in l:
    if x in u:
        u[x]+=1
    else:
        u[x]=1
for x in l:
    if u[x] == 1:
        print(x)'''
'''l = [1, 2, 3, 2, 4]
seen = set()

for x in l:
    if x in seen:
        print("First duplicate is:", x)
        break
    seen.add(x)
'''

# Input: "hello"
# Output: "holle"
'''
l="hello"
vowel="aeiouAEIOU"
for x in l:
    if x in vowel:
        d=x[::-1]
print(d)'''


# Input: [3, 3, 4, 2, 3, 3, 5]
# Output: 3  # appears more than n/2 times

'''l = [3, 3, 4, 2, 3, 3, 5]
d = {}

for x in l:
    d[x] = d.get(x, 0) + 1

n = len(l)
for key in d:
    if d[key] > n // 2:
        print("Majority element is:", key)
        break
'''