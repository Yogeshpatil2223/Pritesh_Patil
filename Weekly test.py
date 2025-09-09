#                      Section A: Theory Questions

'''
1. Differentiate between list, tuple, and set with examples.
-->1- list ;
collection of hetrogenous data, which is inexed and ordered ,
mutable in nature,allowes duplicate vaiue,
element written in aqaure brackets[]
ex:-
    l=[1,2,3,4]
    l1=[5,6]
    l.extend(l1)
    print(l)
tuple:-Tupple ;
collection of hetrogenous data,which is inexed and ordered ,
immutable(unchangle) in nature,allowes duplicate vaiue,
element written in aqaure brackets()    
ex:t=(1,2,3,4)
    t=list(t)
    t.append(5)
    t=tuple(t)
    print(t)
set ;
collection of hetrogenous data,
which is uninexed and  unordered ,
mutable in nature,
 doesent allowes duplicate vaiue(only unique value are allowed)
element written in curly  brackets{}
ex:-s1={1,2,3}
    s2={3,5,6}
    s3=s1.intersection(s2)
    print(s3)    

2. What is the purpose of the `eval()` function in Python? State its advantages and risks.
-->Eval:
    built-in function that parses and evaluates a string as a valid 
    Python expression. It takes a string input, interprets it as 
    code, and executes it within the program.
Advantages of eval()
Dynamic Execution: Allows execution of Python code stored as strings at runtime.

Flexibility: Useful in situations like command interpreters, calculators, and scripting where dynamic expression evaluation is required.

Quick Prototyping: Enables developers to quickly test expressions without writing complete functions

3. Explain the concept of exception handling in Python with syntax.
-->
    Exception handling in Python is a mechanism that allows you to handle runtime errors gracefully, without crashing the program. 
    Instead of letting the program terminate unexpectedly, Python gives you tools to deal with errors in a structured way
    syntax:-
    try:
   
    except SomeException:
    
    else:
    
    finally:
    
  4. What is the difference between `is` and `==` in Python?
  -->  == (Equality Operator)
        Checks if two variables have the same value.
        Compares the data/content of the objects.
        ex:a = [1, 2, 3]
            b = [1, 2, 3]
            print(a == b)  

       is (Identity Operator)
        Checks if two variables refer to the same object in memory.
        Compares the identity/address of the objects.
        It cannot be overridden.     
        a = [1, 2, 3]
        b = [1, 2, 3]
        print(a is b) 

5. How is a dictionary different from other data types like lists and tuples?
-->In Python, dictionaries, lists, and tuples are used to store collections of data, but they are different in structure, behavior, and use cases.
A dictionary is a collection of key-value pairs. Each value is accessed using a unique key. Dictionaries are unordered (before Python 3.7) and insertion-ordered (from Python 3.7 onwards). They are mutable, 
which means items can be added, changed, or removed after the dictionary is created.
A list is an ordered collection of elements that are accessed using their index. Lists are mutable, and they can contain duplicate values.
A tuple is similar to a list but is immutable, which means its contents cannot be changed once it is created. Tuples are also ordered and can contain duplicates.  

6. Describe the working of the `enumerate()` function with an example.
-->Enumerate:
    adds a counter to an iterable (like a list, tuple, or string) 
    and returns it as an enumerate object. 
    This object can then be iterated to access both the index 
    and the value of each element in the iterable.
    l=[1,2,3,4,5,6]

    for x ,y  in enumerate(l):
        print(x,":",y)

7. What are lambda functions? When would you use them?
-->Lambda Function:
       A small ananymous (unknow) function use to perform small task
       have no identify
       can have multiple arument but single expression
    Unlike regular functions defined with def, lambda functions:

    Do not have a name unless assigned to a variable.
    Can take multiple arguments.
    Must contain only one expression (no statements or multiple lines).

8. Write a short note on file handling modes in Python.
-->In Python, file handling modes are used to specify how a file should be opened—for reading, writing, 
    appending, etc. The mode is passed as a string argument to the built-in open() function.

9. What is the role of the `__init__` method in a class?
    --> Python, the __init__ method is a special built-in method used to initialize objects when a class is instantiated.
    It acts like a constructor in other programming languages. 
    The __init__ method is automatically called when a new object of the class is created.


10. Explain the difference between for loop and while loop with examples
-->for Loop
    Used when the number of iterations is known or definite.
    It iterates over a sequence like a list, tuple, string, or range.

Syntax:

    python

    for variable in sequence:
        # loop body
    
        
    while Loop
        Used when the number of iterations is unknown or depends on a condition.

        It keeps running as long as the condition is True.

Syntax:

    python

    while condition:
        # loop body    
    '''                       

#                          Section B: Correct the Code

'''
1.


my_tuple = (1, 2, 3)  
my_tuple=list(my_tuple)
my_tuple.append(4)
my_tuple=tuple(my_tuple)
print(my_tuple)


2.

x=9
if x ==10:  
    print("x is 10")
else:
    print("X is not 10")

3.


def add(a, b): 
    return a + b 

print(add(2,4))


4.


my_list = [1, 2, 3]  
print(my_list[2])


5.


for i in range(5):  
    print(i)

6.


open("C:/Users\/ypati/OneDrive/Desktop/Module/1-Assigement/data.txt", "w")
file= open("C:/Users\/ypati/OneDrive/Desktop/Module/1-Assigement/data.txt", "w")
file.write("Hello")
file.close()   
with open("C:/Users\/ypati/OneDrive/Desktop/Module/1-Assigement/data.txt", "r") as file:
    line=file.readline()
    print(line)

7.


numbers = [1, 2, 3, 4]  
squares = (map(lambda x: x*2, numbers) )
print(list(squares)) 


8.


def divide(x, y):  
    try:  
        return x / y  
    except:  
        print("Error")  
    finally :
        print("Done")

divide(10,2)    

9.


class MyClass:  
    def display(self):  
        print("Hello")  
  
obj = MyClass()  
obj.display()


10.


a = [1, 2]  
b = [3, 4]  
zipped = zip(a, b)  
print(list(zipped))'''


#                    Section C: Write a Code

# 1. Write a program to check if a number is even or odd using a function.

'''def even(n):
    if n % 2 == 0:
        print("Even Number ")
    else:
        print("Odd Number")

n=int(input("Enter a number :")) 
even(n) '''   

#2. Create a list of numbers from 1 to 10 and print their squares using lambda and map.

'''l=[1,2,3,4,5,6,7,8,9,10]
l=map(lambda x:x*2,l)
for x in l:
    print(x,end=" ")'''

# 3. Write a program to count the frequency of each character in a string using a dictionary.

'''l="Yogesh"
d=dict()
for x in l:
    if x in d:
        d[x]+=1
    else:
        d[x]=1
print(d)'''

# 4. Create a function that returns the maximum number from a given list.

'''def max(n):
    max=n[0]
    for x in n:
        if x > max:
            max=x
    return max   

nums=[1,2,3,4,5,6,7,8]
print("Maximun number in the list",max(nums)) '''

# 5. Write a program to create a class `Student` with attributes name and 
'''class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    
    def show(self):
        print(f"Name of Student {self.name} and Age {self.age}")   

class D(Student):
    def __init__(self, name, age,stream):
        super().__init__(name, age)
        self.stream=stream

    def show(self):
        super().show()   
        print(f"Stream of Student {self.stream}")          
        
c=D("Yogesh",21,"Data Science")
c.show()'''


# 6. Write a program to open a file and count the number of lines in it.

'''
file_path = "C:/Users/ypati/OneDrive/Desktop/Module/1-Assigement/data.txt"

try:
    with open(file_path, "r") as file:
        lines = file.readlines()
        count = len(lines)
        print("Number of lines in the file:", count)

except FileNotFoundError:
    print("Bruh, file not found 😬")

except Exception as e:
    print("Something went wrong:", e)


'''

# 7. Accept a string from user and evaluate it using `eval()` to perform the expression.
'''
nums=input("Enter a Number :")
print(eval(nums))'''

# 8. Write a program using `zip()` that combines two lists into a dictionary

'''dict1 = {
    "name": "Yogesh",
    "age": 21,
    "city": "Mumbai"
}

dict2 = {
    "course": "Python",
    "level": "Beginner",
    "duration": "3 months"
}

list=dict1.copy()
list.update(dict2)
print(list)'''


# 9. Create a function that prints all prime numbers between 1 and 50.
'''def prime(num):
    for x in range(2, num + 1):
        for y in range(2, x):
            if x % y == 0:
                break
        else:
            print(x)
prime(50)         
'''

# 10. Write a program that takes input from the user and handles invalid input using exception handling.

# 10. Program that takes input from the user and handles invalid input

try:
    num = int(input("Enter an integer: "))
    print("You entered:", num)
except ValueError:
    print("⚠️ Invalid input! Please enter a valid integer.")
