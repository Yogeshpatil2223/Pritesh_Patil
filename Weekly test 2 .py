#                                      SECTION A: THEORY QUESTIONS
'''

1. Define abstraction and encapsulation in OOP with one example for each.
-->Abstraction: Abstraction in python is the concept of explosing of neccerry
    functionality and while hideing complex internal detials often impletend using class and method
    example:
    from abc import ABC, abstractmethod

    # Base abstract class
    class Shape(ABC):
    @abstractmethod
    def copy(self):
        pass

    class Square(Shape):
    def copy(self):
        print("Hello World")

    
    sq = Square()
    sq.copy()

   Encapsulation:Encapsulation in python is the pritice of binding the data and method into a single unit
   and controlling the access to that data using access modifier
   example:
   class Test:
    def __init__(self):
        self.__x = 10  # private

    def get_x(self):
        return self.__x

    obj = Test()
    print(obj.get_x())  
----------------------------------------------------------------------------------------------------------------------
2. What is the difference between lambda functions and regular functions in Python?
-->lambda is the anynous (unknow) function that there no identiy they are define lambada
   using lambda keyword. and lambda function single expression and multiple argument.
   lambda function can perform small stask
   Syntax: lambda arguments: expression
   regular expression:the regular function is created using def keyword,they have must name
   and regular function can contain multiple statement and regular expression is used to
   reusable and bigger blocks of code. 
--------------------------------------------------------------------------------------------------------------------------
3. Explain the role of the enumerate() function and give an example of when it is useful.
-->Enumerate function in python is the  that add the counter the to an iterable and return 
 the is an enumatate object containg the index and value pair starting from the specific index
 example:
 fruits = ["apple", "banana", "cherry"]

for index, fruit in enumerate(fruits, start=1):
    print(index, fruit)
-----------------------------------------------------------------------------------------------------------------------------
4. What is the difference between zip() and map() in Python?
-->zip() → A built-in Python function that takes two or more iterables and returns an iterator of tuples, 
    where each tuple contains elements from the iterables at the same position.  
    map() → A built-in Python function that takes a function and one or more iterables, applies the function
    to the elements of the iterables, and returns an iterator with the results.  
-----------------------------------------------------------------------------------------------------------------------------------
5. Describe the purpose and usage of the eval() function. Mention one security risk of using it.
-->The eval() function is used to evaluate a string containing a valid Python expression and returns the result of the expression. 
   It parses the expression passed as a string, executes it, and returns the output.
   Security Risk:
   Using eval() with untrusted input is dangerous because it can execute arbitrary code, potentially allowing attackers to run malicious commands,
     access sensitive data, or harm the system.
-------------------------------------------------------------------------------------------------------------------------------------
6.Cin NumPy arrays? Give an example for converting a 1D array to a 3x3 2D array.   
-->reshape() lets you change the shape of a NumPy array without changing its data. So you can take a 1D array and turn it into a 2D, 3D,
   or any shape that fits the total number of elements.
   example:
   import numpy as np

    arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])  
    new_arr = arr.reshape(3, 3)                  

    print(new_arr)
-------------------------------------------------------------------------------------------------------------------------------------------------
7. Differentiate between horizontal and vertical stacking in NumPy.
-->horizontal:it is join the array is side by side  and array have the same number of rows
   Like putting two blocks next to each other, left to right.
   example:import numpy as np
    a = np.array([[1, 2], [3, 4]])
    b = np.array([[5, 6], [7, 8]])
    np.hstack((a, b))
    # Output:
    # [[1 2 5 6]
    #  [3 4 7 8]]
   vertical:it is join the aray is top to bottom Arrays must have the same number of columns (same width).
   Like stacking blocks one on top of another.
   example:
    a = np.array([[1, 2], [3, 4]])
    b = np.array([[5, 6], [7, 8]])
    np.vstack((a, b))
    # Output:
    # [[1 2]
    #  [3 4]
    #  [5 6]
    #  [7 8]]
--------------------------------------------------------------------------------------------------------------------------------------------------    
8. Explain how exception handling works in Python with try, except, and finally blocks.
-->Exception handling is a mechanism to handle runtime errors so that the normal flow of the program can be maintained. Python provides try, 
   except, and finally blocks to manage exceptions.
   try block:
    Contains the code that might raise an exception.
    except block:
    Catches and handles the exception if it occurs in the try block. Multiple except blocks can handle different exceptions.
    finally block:
    Contains code that will always execute, regardless of whether an exception was raised or not. Typically used for cleanup activities.
------------------------------------------------------------------------------------------------------------------------------
9. Define inheritance and polymorphism in OOP with examples.
-->Inheritance:
    Inheritance is a fundamental concept in Object-Oriented Programming (OOP) where a new class (called a subclass or child class) derives properties and behaviors 
    (methods) from an existing class (called a superclass or parent class). This promotes code reusability and hierarchical classification.
    Example:
        class Animal:
        def speak(self):
            print("Animal sound")

    class Dog(Animal):  # Dog inherits from Animal
        def speak(self):
            print("Bark!")
            
    d = Dog()
    d.speak()  # Output: Bark!

    Polymorphism:
    Polymorphism means “many forms.” It allows objects of different classes to be treated as instances of a common superclass. It typically involves method overriding,
    where subclasses provide a specific implementation of a method that is already defined in the parent class.
    Example:
        class Cat(Animal):
        def speak(self):
            print("Meow!")

    def animal_sound(animal):
        animal.speak()

    animal_sound(Dog())  # Bark!
    animal_sound(Cat())  # Meow!
-------------------------------------------------------------------------------------------------------------------------------------------------------------------    
10. What is the difference between randint() and random() functions from the random module?
--> ANS :random.random()
    Generates a random floating-point number.
    Returns a float in the interval [0.0, 1.0), meaning it includes 0.0 but excludes 1.0.
    Ideal when you need a random float for simulations, probabilistic algorithms,
    or generating random percentages.

    random.randint(a, b)
    Generates a random integer.
    Returns an integer N such that a < N < b; both endpoints are inclusive.
    Useful when you need a random whole number within a specific range, 
    simulating dice rolls or selecting random indices.
    '''
#                                SECTION B: CORRECT THE CODE 

'''
1.
def add(a,b):
    return a+b
print(add(3,5))

2.
nums = [1, 2, 3]
for index, value in enumerate(nums):
    print(index, ":",value)

3.

f = open("data.txt", "r")
content = f.read()
f.close
print(content)


4.

import numpy as np

arr = np.array([1,2,3,4,5,6])
reshaped = arr.reshape(2,3)
print(reshaped)

5.

import numpy as np

a = np.array([[1,2],[3,4]])
b = np.array([[5,6]])
result = np.concatenate((a,b))
print(result)


6.

try:
    x = int("abc")
except ValueError:
    print("Value error")
finally:
    print("Done")


7.

class Test:
    def __init__(self):
        print("Constructor")

obj = Test()   

8.

double = lambda x: x**2
print(double(2,4))

9.

import random
print(random.randint(1,10))


10.

arr = np.array([3,1,4,2])
sorted_arr = np.sort(arr)
print(sorted_arr)
'''

#                                      SECTION C: WRITE THE CODE


# 1. Write a Python function to calculate the sum of digits of a given number.
'''
def fun(num):
    sum=0
    while num !=0:
        d=num%10
        sum=sum+d
        num=num//10
    print(f"The the sum of  := {sum}")  
num=int(input("Enter a number :"))
fun(num)
'''

# 2. Write a program to merge two lists element-wise using zip()
'''l=[1,2,3,4,5,6,7]
l1=[2,3,4,5,6,7,8]
c=zip(l,l1)
print(list(c))
'''
#3. Write a program that reads a file data.txt and prints the number of words in it.
'''
f = open("data.txt", "r")
content = f.read()
word=content.split()
count=len(word)
f.close
print(content)
print("The length of word",count)'''

# 4. Write a program to create a NumPy 2D array of shape 3x3 with random integers between 1 and 50.

import numpy as np
'''
arr=np.random.randint(1,51,size=(3,3))
print(arr)
'''

#5. Write a program to stack two NumPy arrays vertically and horizontally.
'''a=np.array([
            [ 2 ,27 ,40],
            [ 8,19 ,8],
            [25 ,28 ,18]
            ])
a=np.vstack(a)
print(a)
a=np.hstack(a)
print(a)'''

#  6. Write a program using a lambda function to check if a number is divisible by 5
'''
c = lambda x: x % 5 == 0
num = int(input("Enter a number: "))
if c(num):
    print("Number is divisible by 5:")
else:
    print("Number is not divisible by 5")
    '''

# 7. Write a class with a constructor to set and get the name of a student, and demonstrate encapsulation.
'''
class Pritesh:
    def __init__(self,name):
        self.__name=name

    def get_name(self):
        print("Name of student :",self.__name)

    def set_name(self,name):
        self.__name=name

obj=Pritesh("Yogesh")
obj.get_name()
obj.set_name("Aniket")
obj.get_name()               


    '''

#8. Write a program to find the maximum value in a NumPy array using a loop.

'''a=np.array([
            [ 2 ,27 ,40],
            [ 8,19 ,8],
            [25 ,28 ,18]
            ])
max=0
for x in np.nditer(a):
    if x > max:
        max=x
print(max)        '''

# 9. Write a program to handle division by zero using exception handling.
 
'''try:
    num=int(input("Enter a number :"))
    nums=int(input("Enter a number:"))
    c=num/nums
    print("The division",c)
except ZeroDivisionError:
    print("This is Zero division Error")
finally:
    print("Thank You")    
'''

#10. Write a program to filter all even numbers from a NumPy array using boolean indexing.
a=np.array([
            [ 2 ,27 ,40],
            [ 8,19 ,8],
            [25 ,28 ,18]
            ])
l=[]
for x in np.nditer(a):
    if x % 2 == 0:
        l.append(x)
print(list(l))