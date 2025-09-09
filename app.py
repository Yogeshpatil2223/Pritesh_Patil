#  1. Define a class Car with attributes make, model, and year. Create an object and print its attributes.
'''class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year


obj = Car("Toyota", 20, 2022)


print("Make:", obj.make)
print("Model:", obj.model)
print("Year:", obj.year)
'''
# 2. Write a class Rectangle with methods to calculate area and perimeter.
'''

class rectangl:
    def __init__(self,length,width):
        self.length=length
        self.width=width

    def area(self):
        c=self.length*self.width
        print("The Area of Rectangel",c)    

    def perimeter(self):
        d=2*(self.length+self.width)
        print("Parameter or Area",d)    

obj = rectangl(12,23)
obj.area()
obj.perimeter()    '''  


#3. Define a class BankAccount with methods to deposit, withdraw, and check balance.

'''class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def checkbalance(self):
        print("Available Balance:", self.balance)

    def deposit(self):
        amount = int(input("Enter an amount for deposit: "))
        self.balance += amount
        print("Money deposited. New Balance:", self.balance)

    def withdraw(self):
        amount = int(input("Enter the amount to withdraw: "))
        if amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amount
            print("Amount withdrawn:", amount)
            print("Remaining Balance:", self.balance)


obj = BankAccount(1000)
obj.checkbalance()
obj.deposit()
obj.withdraw()
'''

# 4. Create a class Student with attributes name and marks. Add a method to calculate the grade based on marks.        


        
'''class student:
    def __init__(self,name,mark):
        self.name=name
        self.mark=mark

    def grad(self):
        if self.mark >= 90:
            print("Grade A")    
        elif self.mark < 75:
            print("Grade B")    
       
        elif self.mark < 60:
            print("Grade C")
        else:
            print("Fail")

name=str(input("Enter the student name :")) 
mark=int(input("Enter the marks :"))  

obj=student(name,mark)
obj.grad()'''


# 5. Write a class Circle with a method to compute the circumference given the radius.
'''import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def circumference(self):
        d = 2 * math.pi * self.radius
        print("Circumference is:", d)

radius = float(input("Enter the radius: "))

obj = Circle(radius)
obj.circumference()
'''

# 6. Define a class Employee with a method to display employee details and another to apply a salary hike.
'''
class Employee:
    def __init__(self,name,emp_id,salary):
        self.name=name
        self.emp_id=emp_id
        self.salary=salary

    def sala(self):
        print("Name Of Employe :",self.name)    
        print("Name Of Employe :",self.emp_id)  
        print("Name Of Employe :",self.salary)  

    def hike(self,percent):
        hike_ammount=self.salary* (percent / 100)
        self.salary+=hike_ammount
        print(f"Salary increased by {percent}%. New salary: ₹{self.salary:.2f}")
        

emp = Employee("Yogesh", 101, 50000)
emp.sala()
emp.hike(10)  '''
      

# 7. Create a class Book with attributes for title, author, and price. Add a method to apply a discount on price.
'''
class Book:
    def __init__(self,title,author,price):
        self.title=title
        self.author=author
        self.price=price

    def att(self):
        print("Name of Book :=",self.title)   
        print("Author of Book :=",self.author)
        print("Price of Book ₹ :",self.price) 

    def discount(self,percent):
        discount_ammount=self.price* (percent / 100)
        self.price-=discount_ammount
        print(f"Salary increased by {percent}%. New salary: ₹{self.price:.2f}")


b = Book("Wings of Fire", "A.P.J. Abdul Kalam", 300)
b.att()
b.discount(20) '''
      
# 8. Write a class Point representing a point in 2D space with methods to calculate distance from origin.

'''import math
class point:
    def __init__(self,x,y):
        self.x=x
        self.y=y

    def distience(self):
        distance = math.sqrt(self.x**2+self.y**2)
        print("The distance of the Second Point",distance)

x=int(input("Enter a First Point :"))
y=int(input("Enter a Second Point :"))


obj=point(x,y)
obj.distience()'''


# 9. Define a class Account that keeps track of the account number and balance, and has methods for deposit and withdrawal with balance checks.

'''class Account:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance

    def check(self):
        print("Balance of Account:", self.balance)

    def deposit(self):
        amt = int(input("Enter the amount for deposit: "))
        if amt > 0:
            self.balance += amt
            print("Amount Deposited:", amt)
            print("New Balance:", self.balance)
        else:
            print("Deposit amount must be greater than 0.")

    def withdraw(self):
        amt = int(input("Enter amount to withdraw: "))
        if amt > self.balance:
            print("Insufficient Balance")
        else:
            self.balance -= amt
            print("Amount Withdrawn:", amt)
            print("Remaining Balance:", self.balance)



correct_account_number = 7499827934,8010995944
entered_account_number = int(input("Enter Account Number: "))

if entered_account_number == correct_account_number:
    print("Account Number is Correct.")
    obj = Account(correct_account_number, 1000) 

    while True:
        print("\n-------- Menu --------")
        print("1 - Check Balance")
        print("2 - Deposit Amount")
        print("3 - Withdraw Amount")
        print("0 - Exit")
        
        choice = input("Enter your choice: ")

        if choice == "1":
            obj.check()
        elif choice == "2":
            obj.deposit()
        elif choice == "3":
            obj.withdraw()
        elif choice == "0":
            print("Exiting... Thank you!")
            break
        else:
            print("Invalid Choice. Try Again.")
else:
    print("Invalid Account Number")

'''

 
#10. Create a class Animal with a method sound(). Create subclasses Dog and Cat that override sound().
'''
class Animal:
    def sound(self):
        print("print the sound")

class Dog(Animal):
    def sound(self):
        print("Dog sound Bhow bhow")

class Cat(Animal):
    def sound(self):
        print("Cat say mow mow")   


a=Animal()
c=Dog()
b=Cat()

a.sound()
c.sound()
b.sound()'''


#11 Define a class Person with private attributes and getter/setter methods for name and age


'''class Person:
    def __init__(self,name,age):
        self.name=name
        self__age=age
'''
# not covred

# 12. Write a class Calculator with static methods for add, subtract, multiply, and divide.

'''class Calculator:

    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def sub(a, b):
        return a - b

    @staticmethod
    def mul(a, b):
        return a * b

    @staticmethod
    def divide(a, b):
        if b != 0:
            return a / b
        else:
            return "Cannot divide by zero"

a = 10
b = 5

print("Addition:", Calculator.add(a, b))    
print("Subtraction:", Calculator.sub(a, b))   
print("Multiplication:", Calculator.mul(a, b))
print("Division:", Calculator.divide(a, b))
'''

# 13. Create a class Student with a class variable to count the number of students created.


'''class student:
    cout=0
    def __init__(self,name):
        self.name=name
        student.cout+=1

s1 = student("Amit")
s2 = student("Priya")
s3 = student("Rahul")

print("Total students created:", student.cout)'''


        


 # 14. Define a class Library that holds a list of books and methods to add, remove, and display books.


'''class Library:
    def __init__(self, boo):
        self.book = boo

    def check_books(self):
        print("Available Books:", self.book)
        book_name = input("Enter a book to check: ")
        if book_name in self.book:
            print("Book is available in the library.")
        else:
            print("Book is not available in the library.")

    def addbook(self):
        new_book = input("Enter a new book to add: ")
        self.book.append(new_book)
        print("Book has been added.")
        print("Updated library books:", self.book)

    def removebook(self):
        book_to_remove = input("Enter a book to remove: ")
        if book_to_remove in self.book:
            self.book.remove(book_to_remove)
            print("Book has been removed.")
        else:
            print("Book not found in the library.")
        print("Updated library books:", self.book)



lib = Library(["Harry Potter", "1984", "The Hobbit"])


while True:
    print("\n-------- Menu --------")
    print("1 - Check Book")
    print("2 - Add Book")
    print("3 - Remove Book")
    print("0 - Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        lib.check_books()
    elif choice == "2":
        lib.addbook()
    elif choice == "3":
        lib.removebook()
    elif choice == "0":
        print("Exiting... Thank you!")
        break
    else:
        print("Invalid Choice. Try Again.")
'''

# 15. Write a class Vehicle and inherit it in classes Car and Bike, adding specific attributes

'''class Vehical:
    def __init__(self,name,model):  
        self.name=name
        self.model=model

class Car(Vehical):
    def ca(self):
        print("Name Of Car",self.name)
        print("Name Of model",self.model)

class bike(Vehical):
    def bi(self):
        print("Name Of bike",self.name)
        print("Name Of model",self.model)


car_obj = Car("Toyota", "Innova")
bike_obj = bike("Yamaha", "R15")


car_obj.ca()
bike_obj.bi()
'''
        

 #Create a class Time with hours, minutes, and seconds attributes and a method to display time in HH\:MM\:SS format.
'''import time

class Time:
    def __init__(self, hour, minutes, second):
        self.hour = hour
        self.minutes = minutes
        self.second = second

class Hou(Time):
    def show_hour(self):
        print("Hour:", self.hour)

class Minutes(Time):
    def show_minutes(self):
        print("Minutes:", self.minutes)

t = Hou(2, 30, 45)
t.show_hour()

m = Minutes(2, 30, 45)
m.show_minutes()'''

# 17. Define a class Movie with attributes name, director, and year. Write a method to check if the movie is a classic (released before 2000).

'''class Movie:
    def __init__(self,name,director,year):
        self.name=name                                                              
        self.drector=director
        self.year=year

    def PVR(self):
        print("Movie Name:",self.name)
        print("Director Name :",self.drector)
        if self.year > 2000:
            print("Classic Movie",self.year)
        else:
            print("Not Classic Movie",self.year)

new=input("Enter the Movie Name :")
dir=input("Enter the Director Name :")    
yea=int(input("Enter a Movie Of Year"))            

obj=Movie(new,dir,yea)

obj.PVR()'''

 

# 18. Write a class Fraction with numerator and denominator and methods to add, subtract, multiply, and divide fractions.

# 19. Create a class Employee with a constructor that takes name and salary, and a method to display employee details.

'''class Movie:
    def __init__(self,name,director,year):
        self.name=name                                                              
        self.drector=director
        self.year=year

    def PVR(self):
        print("Name of Employee:",self.name)
        print("Emp Id:",self.drector)
        print("Salary Of Employee",self.year)

new=input("Enter the Name :")
dir=input("Enter the Id :")    
yea=int(input("Enter The Salary"))            

obj=Movie(new,dir,yea)

obj.PVR()'''


 
# 20. Write a class Shape with an abstract method area() and implement it in subclasses Square and Triangle



                          # Assitement 2

# 1. Define a class Person with a constructor that initializes name and age attributes.

'''class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_student(self):
        print("Name of student:", self.name)
        print("Age of student:", self.age)

name = input("Enter a Name: ")
age = int(input("Enter Age: "))


p = Person(name, age)
p.show_student()'''


# 2. Write a class Car with a constructor that initializes make, model, and year


'''class car:
    def __init__(self,model,year):
        self.model=model
        self.year=year

    def carr(self):
        print("Model of Car",self.model)
        print("Year Of car",self.year)

obj=car("Tesala",2024)
obj.carr()            
        '''



#  Create a class Student where the constructor initializes name and marks.

'''class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)


s1 = Student("Yogesh", 85)
s1.display()
'''
# 4. Define a class Rectangle with a constructor that takes length and width.

'''class Rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width
        self.area=0

    def angle(self):
        self.area=self.length*self.width
        print("Length Of Rectangle :",self.length)    
        print("Width Of rectangle :",self.width)
        print("Area of Rectangle",self.area)

length=int(input("Enter a Length :"))
width=int(input("Enter a Width :"))     

obj=Rectangle(length,width)

obj.angle()'''


# 5. Write a class Employee with a constructor to initialize employee ID and salary.

'''class Employee:
    def __init__(self, emp_id, salary):
        self.emp_id = emp_id
        self.salary = salary

    def display(self):
        print("Employee ID:", self.emp_id)
        print("Salary:", self.salary)


emp_id = input("Enter Employee ID: ")
salary = input("Enter Salary: ")

emp = Employee(emp_id, salary)
emp.display()
'''


 #6. Create a class Circle with a constructor that initializes the 
 
'''class Circle:
    def __init__(self, radius):
        self.radius = radius

    def display(self):
        print("Radius of Circle:", self.radius)


radius = float(input("Enter Radius: "))
c = Circle(radius)
c.display()
'''


 # 7. Write a class Book where the constructor initializes title, author, and price


'''class Book:
    def __init__(self,title,author,price):
        self.title=title
        self.author=author
        self.price=price


    def display(self):
        print("Title of Book :",self.title)
        print("Author of Book :",self.author)
        print("Price of Book :",self.price)


obj=Book("Yogesh","Patil",2999)

obj.display()'''


# 8. Define a class Point with a constructor to initialize x and y coordinates.

'''class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y


    def display(self):
        print("X Axis :",self.x)    
        print("Y Axis :",self.y)  


obj=Point(4,5)
obj.display()   '''       


# 9. Create a class BankAccount with a constructor that sets account number and initial balance.

'''class BankAccount:
    def __init__(self, account_number, initial_balance):
        self.account_number = account_number
        self.balance = initial_balance

    def display_account(self):
        print("Account Number:", self.account_number)
        print("Account Balance: ₹", self.balance)


account = BankAccount("1234567890", 5000)
account.display_account()'''


# 10. Write a class Movie with a constructor that initializes name and release year.

'''class Movie:
    def __init__(self, name, release_year):
        self.name = name
        self.release_year = release_year

    def display_movie(self):
        print("Movie Name:", self.name)
        print("Release Year:", self.release_year)


m = Movie("Inception", 2010)
m.display_movie()
 '''

# 11. Define a class Laptop with a constructor to initialize brand, model, and price.

'''
class Laptop:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def display_laptop(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Price: ₹", self.price)


l1 = Laptop("Dell", "Inspiron 15", 55000)
l1.display_laptop()
'''

# 12. Create a class Animal with a constructor to initialize species and age. 

'''class Laptop:
    def __init__(self, species, age):
        self.species = species
        self.age = age
     

    def display_laptop(self):
        print("species:", self.species)
        print("age:", self.age)
     


l1 = Laptop("Tiger",32)
l1.display_laptop()'''


# 13. Write a class Student with a default constructor (no parameters) that sets default values.
'''
class Student:
    def __init__(self):
       self.name = "Yogesh"
       self.clas= "Bca"
       self.Roll=21

    def display(self):
        print("Name Of Student",self.name)   
        print("Class :",self.clas)
        print("Roll No :",self.Roll)

obj=Student()
obj.display()   '''



 # 14. Define a class Employee with multiple constructors (using @classmethod) to initialize from different data

'''class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @classmethod
    def from_string(cls, emp_str):
        name, salary = emp_str.split(",")
        return cls(name, int(salary))

    @classmethod
    def default_employee(cls):
        return cls("Unknown", 0)

    def display(self):
        print("Name:", self.name)
        print("Salary: ₹", self.salary)


emp1 = Employee("Alice", 70000)
emp2 = Employee.from_string("Bob,50000")
emp3 = Employee.default_employee()

emp1.display()
print("---")
emp2.display()
print("---")
emp3.display()
'''


# 15. Create a class Time with a constructor that initializes hours, minutes, and seconds.
'''
class Time:
    def __init__(self, hour, minutes, second):
        self.hour = hour
        self.minutes = minutes
        self.second = second

class Hou(Time):
    def show_hour(self):
        print("Hour:", self.hour)

class Minutes(Time):
    def show_minutes(self):
        print("Minutes:", self.minutes)


class Second(Time):
    def show_second(self):
        print("Second:", self.second)


t = Hou(2, 30, 45)
t.show_hour()

m = Minutes(2, 30, 45)
m.show_minutes()

m = Second(2, 30, 45)
m.show_second()'''



 # 16. Write a class Product with a constructor that takes product name and price.

'''class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def display_product(self):
        print("Product Name:", self.name)
        print("Price: ₹", self.price)


p1 = Product("Smartphone", 15000)
p1.display_product()'''


# 17. Define a class Customer where the constructor accepts name and a list of purchased items.

'''class Customer:
    def __init__(self, name, purchased_items):
        self.name = name
        self.purchased_items = purchased_items

    def display_customer(self):
        print("Customer Name:", self.name)
        print("Purchased Items:")
        for item in self.purchased_items:
            print("-", item)


c1 = Customer("Rahul", ["Laptop", "Mouse", "Keyboard"])
c1.display_customer()'''



 #18. Create a class Flight with a constructor initializing flight number, source, and destination.

'''class Flight:
    def __init__(self, flight_number, source, destination):
        self.flight_number = flight_number
        self.source = source
        self.destination = destination

    def display_flight(self):
        print("Flight Number:", self.flight_number)
        print("Source:", self.source)
        print("Destination:", self.destination)


f1 = Flight("AI202", "Mumbai", "Delhi")
f1.display_flight()'''


# 19. Write a class Rectangle that calculates area using values initialized in the constructor.

'''class Rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width
        self.area=0

    def angle(self):
        self.area=self.length*self.width
        print("Length Of Rectangle :",self.length)    
        print("Width Of rectangle :",self.width)
        print("Area of Rectangle",self.area)

length=int(input("Enter a Length :"))
width=int(input("Enter a Width :"))     

obj=Rectangle(length,width)

obj.angle()'''

# 20. Define a class Car with a constructor that prints a message each time an object is created.

class Car:
    def __init__(self):
        print("A new Car object has been created!")


c1 = Car()
c2 = Car()
