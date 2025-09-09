nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]

def binary_palindrome(n):
    binary = ""
    while n > 0:
        binary = str(n % 2) + binary
        n //= 2
    return binary

def is_palindrome(s):
    return s == s[::-1]

result = []

for num in nums:
    binary = binary_palindrome(num)
    if is_palindrome(binary):
        result.append(num)

print(result)







#Create a class Person with attributes name and age. Create another class Student that inherits from Person and adds an attribute marks. 
# Write a method to display all information.
#

'''class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age


    def show(self):
        print("Student Name :",self.name)
        print("Age of Student :",self.age)    

class Student(Person):
    def __init__(self,name,age,marks):
        super().__init__(name,age)
        self.marks=marks


    def display(self):
        print("Marks Of student :",self.marks)   


s=Student("Yogesh",21,45)        
s.show()
s.display()'''


'''Create a base class Animal with a method sound(). Create two child classes Dog and Cat, and override the sound() method. 
Call the methods using object of child classes.'''

'''class Animal:
    def()'''