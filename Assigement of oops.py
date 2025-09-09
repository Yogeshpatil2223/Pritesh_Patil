#------------------------------------------------Assigement 1------------------------------------------------------

#1. Create a base class Vehicle with attributes make and model. Derive a class Car from it and add an attribute doors.

'''class Vehical:
    def __init__(self,make,model):
        self.make=make
        self.model=model


class car(Vehical):
    def __init__(self, make,model,doors):
        super().__init__(make,model)
        self.doors=doors


    def show(self):
        print("Make",self.make)
        print("Model",self.model)
        print("Doors",self.doors)  
       

obj=car("Toyota","Forchunar",4)        
obj.show()
    '''

# 2. Write a base class Animal with a method sound(). Derive classes Dog and Cat that override sound().

'''class Animal:
    def sound(self):
        print("Sounnnnd")

class Dog(Animal):
    def sound(self):
        super().sound()        
        print("Dog Bark")

class Cat(Dog):
    def sound(self):
        super().sound()
        print("Cat Say mauuu")

obj=Cat()
obj.sound()        
'''

# 3. Define a class Person and derive a class Employee that adds a salary attribute.

'''class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

class Employee(Person):
    def __init__(self,name,age,salary):
        super().__init__(name,age)  
        self.salary=salary

    def show(self):
        print("Name:",self.name)
        print("Age:",self.age)    
        print("Salary:",self.salary)


obj=Employee("Yogesh",21,700000)
obj.show()        '''


# 4. Create a class Shape with a method area(). Derive classes Rectangle and Circle that implement area().
'''import math

class Shape:
    def area(self):
        print("Shape Of Area ")

class Rectangel(Shape):
    def __init__(self,length,width):
        self.length=length
        self.width=width

    def area(self):
        area=self.length*self.width
        print("Area of Rectangle",area)    

class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius

    def area(self):
        rec= math.pi * (self.radius ** 2)  
        print("Radius Of Area :",rec)   
          
obj=Rectangel(10,20)
obj.area()          
c=Circle(7)
c.area()'''


# 5. Write a base class Account with balance attribute and methods for deposit and withdrawal. Derive SavingsAccount and CurrentAccount.
'''class Account:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self):
        amount = int(input("Enter the amount to deposit: "))
        self.balance += amount
        print("Amount Deposited:", amount)
        print("New Balance in Account:", self.balance)

    def withdrawal(self):
        amount = int(input("Enter the amount to withdraw: "))
        if amount > self.balance:
            print("Insufficient Balance.")
        else:
            self.balance -= amount
            print("Amount Withdrawn:", amount)
            print("Remaining Balance:", self.balance)

class SavingsAccount(Account):
    def __init__(self, balance, interest):
        super().__init__(balance)
        self.interest = interest  

    def add_interest(self):
        interest_amt = self.balance * (self.interest / 100)
        self.balance += interest_amt
        print(f"Interest Added: {interest_amt}")
        print(f"Balance after interest: {self.balance}")

class CurrentAccount(Account): 
    def __init__(self, balance, limit):
        super().__init__(balance)
        self.limit = limit 

    def withdrawal(self):
        amount = int(input("Enter the amount to withdraw: "))
        if amount > self.balance + self.limit:
            print("Overdraft limit exceeded. Transaction denied.")
        else:
            self.balance -= amount
            print("Amount Withdrawn:", amount)
            print("Remaining Balance (may be negative if overdrafted):", self.balance)


acc = CurrentAccount(1000, 500)  
acc.deposit()
acc.withdrawal()  
'''

'''# 6. Create a base class Person with name and age attributes. Derive a class Student that adds marks attribute.

class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

class Student(Person):
    def __init__(self, name, age,marks):
        super().__init__(name, age)  
        self.marks=marks

    def show(self):
        print("Name :",self.name)
        print("Age:",self.age)
        print("Marks of Student :",self.marks) 


obj=Student("Yogesh",21,300)
obj.show()             
'''

# 7. Define a class Bird with method fly(). Derive Parrot and Penguin classes where Penguin overrides fly() to print “Cannot fly”.

'''class Bird:
    def fly(self):
        print("Birds Can be fly :")

class Parot(Bird):
    pass

class Peguvin(Bird):
    def fly(self):
        super().fly()
        print("Peguvin Can not fly")

g=Parot()
g.fly()
obj=Peguvin()
obj.fly()        

'''

# 8. Write a base class Employee with method to display details. Derive Manager and Developer classes with specific methods.

'''class Employee:
    def __init__(self, name, emp_id):
        self.name = name
        self.emp_id = emp_id

    def display_details(self):
        print("Employee Name:", self.name)
        print("Employee ID:", self.emp_id)

class Manager(Employee):
    def __init__(self, name, emp_id, department):
        super().__init__(name, emp_id)
        self.department = department

    def manage_team(self):
        print(f"{self.name} is managing the {self.department} department.")

class Developer(Employee):
    def __init__(self, name, emp_id, programming_language):
        super().__init__(name, emp_id)
        self.language = programming_language

    def write_code(self):
        print(f"{self.name} is writing code in {self.language}.")

print(" Manager Details")
m = Manager("Yogesh", 101, "Sales")
m.display_details()
m.manage_team()

print("\n Developer Details")
d = Developer("Alex", 102, "Python")
d.display_details()
d.write_code()

'''

# 9. Create a class Device and derive Smartphone and Laptop classes with additional attributes.

'''class Device:
    def __init__(self,name,model,price):
        self.name=name
        self.model=model
        self.price=price

class Smartphone(Device):
    def __init__(self, name, model, price):
        super().__init__(name, model, price)

    def show(self):            
        print("Name Of Phone:-",self.name)
        print("Model Of Phone:-",self.model)
        print("Price Of Phone:-",self.price)
        
class Laptop(Device):
    def __init__(self, name, model, price):
        super().__init__(name, model, price)

    def dispaly(self):            
        print("Name Of Laptop:-",self.name)
        print("Model Of Laptop:-",self.model)
        print("Price Of Laptop:-",self.price)
        
c=Smartphone("Apple","Iphone 16",70000)
c.show()
print()
d=Laptop("Ienovo","Loq",65000)
d.dispaly()        
'''

# 10. Define a class Animal with a constructor initializing name. Derive Dog class and call the base constructor using super().

'''class Animal:
    def __init__(self, name):
        self.name = name
        print(f"Animal created: {self.name}")

class Dog(Animal):
    def __init__(self, name):
        super().__init__(name)  
        print(f"Dog created: {self.name}")


d = Dog("Bruno")
'''


# 11. Create a class Person and derive Teacher class. Override a method to display customized details.
'''
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

class Teacher(Person):
    def __init__(self, name, age,subject):
        super().__init__(name, age) 
        self.subject=subject


    def show(self):
        print("Name Of Teacher :",self.name)           
        print("Age Of Teacher :",self.age)
        print("Subject Of Teacher :",self.subject)



obj=Teacher("Pritesh",21,"Python")       
obj.show() '''

# 12. Write a base class Shape with method perimeter(). Derive Square and Triangle classes implementing perimeter().
'''
class Shape:
    def perimeter(self):
        print("Area of shape:")

class Squre(Shape):
    def __init__(self,length,width):
        self.length=length
        self.width=width

    def perimeter(self):
         return self.length*self.width


class  Triangle(Shape):
    def __init__(self,a,b,c):
        self.a=a
        self.b=b
        self.c=c

    def perimeter(self):
        return self.a+self.b+self.c
    

c=Squre(2,5)
print("Perimeter of square:", c.perimeter())

t = Triangle(3, 4, 5)
print("Perimeter of triangle:", t.perimeter())
'''

 
 #13. Create a base class Vehicle with start() method. Derive classes Bike and Car that extend start().

'''class Vehical:
    def start(self):
        print("Vehical can be Start")

class Bike(Vehical):
    def start(self):
        super().start()
        print("Bike start")

class car(Bike):
    def start(self):
        super().start()  
        print("Car can be Start :")


obj=car()
obj.start()              
   '''


# 14. Define a class Employee with salary attribute. Derive Manager class and add bonus attribute.

'''class Employee:
    def __init__(self,salary):
        self.salary=salary

class Manager(Employee):
    def __init__(self, salary,bonus):
        super().__init__(salary)
        self.bonus=bonus

    def display(self):
        print("Salary of Employee",self.salary)
        print("Bonus :",self.bonus)


c=Manager(20000,3000)
c.display()            
'''

 
# 15. Write a base class Computer and derive Desktop and Laptop classes with specific attributes
'''
class Device:
    def __init__(self,name,model,price):
        self.name=name
        self.model=model
        self.price=price

class Desktop(Device):
    def __init__(self, name, model, price):
        super().__init__(name, model, price)

    def show(self):            
        print("Name Of Desktop:-",self.name)
        print("Model Of Desktop:-",self.model)
        print("Price Of Desktop:-",self.price)
        
class Laptop(Device):
    def __init__(self, name, model, price):
        super().__init__(name, model, price)

    def dispaly(self):            
        print("Name Of Laptop:-",self.name)
        print("Model Of Laptop:-",self.model)
        print("Price Of Laptop:-",self.price)

print("Desktop Information :")        
c=Desktop("Apple","Iphone 16",70000)
c.show()

print("\n Laptop Information")
d=Laptop("Ienovo","Loq",65000)
d.dispaly()'''


# 16. Create a class Person and derive multiple classes (Student, Teacher, Staff) from it.

'''class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Name: {self.name}, Age: {self.age}")

class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id

    def display(self):
        super().display()
        print(f"Student ID: {self.student_id}")

class Staff(Person):
    def __init__(self, name, age, department):
        super().__init__(name, age)
        self.department = department

    def display(self):
        super().display()
        print(f"Department: {self.department}")



p = Person("Yogesh", 23)
p.display()

print("\n---")

s = Student("Yogesh", 23, 101)
s.display()

print("\n---")

st = Staff("Yogesh", 23, "Admin")
st.display()
'''


# 17. Write a base class Animal with a class variable counting all animals created. Derive subclasses and increment the count.

'''class Animal:
    count = 0  # class variable

    def __init__(self):
        Animal.count += 1
        print("Animal was created.")

    @classmethod
    def show_count(cls):
        print(f"Total animals created: {cls.count}")


class Dog(Animal):
    def __init__(self):
        super().__init__()
        print("Dog was created.")


class Cat(Animal):
    def __init__(self):
        super().__init__()
        print("Cat was created.")


a1 = Animal()
d1 = Dog()
c1 = Cat()
d2 = Dog()


Animal.show_count()'''

# 18. Create a base class LibraryItem with title and author. Derive Book and Magazine classes.

'''

class LibraryItem:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def display(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")


class Book(LibraryItem):
    def __init__(self, title, author, pages):
        super().__init__(title, author)
        self.pages = pages

    def display(self):
        super().display()
        print(f"Pages: {self.pages}")


class Magazine(LibraryItem):
    def __init__(self, title, author, issue_number):
        super().__init__(title, author)
        self.issue_number = issue_number

    def display(self):
        super().display()
        print(f"Issue Number: {self.issue_number}")



book1 = Book("The Alchemist", "Paulo Coelho", 208)
mag1 = Magazine("National Geographic", "Various", 202)

print("Book Info:")
book1.display()
print("\nMagazine Info:")
mag1.display()
'''
     
# 19. Define a class Vehicle and derive ElectricVehicle that adds battery capacity.


'''class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display_info(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")


class ElectricVehicle(Vehicle):
    def __init__(self, brand, model, battery_capacity):
        super().__init__(brand, model)
        self.battery_capacity = battery_capacity  

    def display_info(self):
        super().display_info()
        print(f"Battery Capacity: {self.battery_capacity} kWh")


ev = ElectricVehicle("Tesla", "Model 3", 75)
ev.display_info()'''
     

  #20. Write a class hierarchy for employees where base class Employee has subclasses FullTimeEmployee and PartTimeEmployee with different pay calculations   


'''  
class Employee:
    def __init__(self, name):
        self.name = name

    def calculate_pay(self):
        pass  

class FullTimeEmployee(Employee):
    def __init__(self, name, monthly_salary):
        super().__init__(name)
        self.monthly_salary = monthly_salary

    def calculate_pay(self):
        return self.monthly_salary


class PartTimeEmployee(Employee):
    def __init__(self, name, hourly_rate, hours_worked):
        super().__init__(name)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_pay(self):
        return self.hourly_rate * self.hours_worked

emp1 = FullTimeEmployee("Ravi", 50000)
emp2 = PartTimeEmployee("Sneha",2555,55)
  
print(f"{emp1.name} gets ₹{emp1.calculate_pay()} this month (Full-time)")
print(f"{emp2.name} gets ₹{emp2.calculate_pay()} for this week (Part-time)") ''' 



#---------------------------------Assigemnt 2------------------------------------------------------

# 1. Define an abstract class Shape with an abstract method area(). Create subclasses Circle and Rectangle that implement area().

'''import math
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        area = self.length * self.width
        print("Area of Rectangle:", area)

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        area = math.pi * self.radius ** 2
        print("Area of Circle:", area)

r = Rectangle(5, 4)
r.area()

c = Circle(3)
c.area()'''


# 2. Create an abstract class Vehicle with an abstract method start_engine(). Implement this method in subclasses Car and Bike

'''from abc import ABC, abstractmethod

 
class Vehical(ABC):
    @abstractmethod
    def start_Engine(self):
        pass

class Bike(Vehical):
    def start_Engine(self):
        print("Bike is starting......")

class car(Bike):
    def start_Engine(self):
        super().start_Engine()
        print("Car is Starting.......") 


c=car()
c.start_Engine()              '''



# 3. Write an abstract class Employee with an abstract method calculate_salary(). Derive subclasses that implement this method differently.

'''from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def calculate_salary(self):
        pass

class PartTime(Employee):
    def __init__(self, name, salary):
        super().__init__(name)
        self.salary = salary

    def calculate_salary(self):
        print(f"Part-Time Employee: {self.name}, Salary: ₹{self.salary}")

class FullTime(Employee):
    def __init__(self, name, hourly_rate, monthly_hours):
        super().__init__(name)
        self.hourly_rate = hourly_rate
        self.monthly_hours = monthly_hours

    def calculate_salary(self):
        salary = self.hourly_rate * self.monthly_hours
        print(f"Full-Time Employee: {self.name}, Salary: ₹{salary}")


p1 = PartTime("Yogesh", 12000)
p1.calculate_salary()

f1 = FullTime("Ankit", 500, 160)
f1.calculate_salary()
'''

# 4. Define an abstract class Animal with an abstract method make_sound(). Create subclasses Dog and Cat with specific sounds

'''
from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def make_sound(self):
        pass

class Dog(Animal):
    def make_sound(self):
        print("Woof woof!")

class Cat(Animal):
    def make_sound(self):
        print("Meow meow!")


dog = Dog()
cat = Cat()

dog.make_sound()  
cat.make_sound()  

'''

# 5. Create an abstract class BankAccount with abstract methods deposit() and withdraw(). Implement them in subclasses.

'''from abc import ABC, abstractmethod

class BankAccount(ABC):
    def __init__(self,balance):
        self.balance=balance

        @abstractmethod
        def deposit(self):
            pass
        def withdraw(self):
            pass

class Deposit(BankAccount):
    def deposit(self,ammout):
        self.balance+=ammout
        print("Ammout will be credited :",ammout)
        print(f"Total Ammount :,₹{self.balance}")
        

    def withdraw(self,ammout):
        if ammout > self.balance:
            print("Insufficient funds!")
        else:
            self.balance -= ammout
            print(f"Withdrew ₹{ammout}. Remaining balance: ₹{self.balance}")

account = Deposit(1000)
account_deposit=int(input("Enter a ammount :"))
account.deposit(account_deposit)
account_withdraw=int(input("Enter a ammount :"))
account.withdraw(account_withdraw)'''
          

# 6. Define an abstract class FileHandler with abstract methods open_file() and close_file(). Create subclasses for handling different file types

'''from abc import ABC, abstractmethod



class FileHandler(ABC):
    @abstractmethod
    def open_file(self):
        pass

    @abstractmethod
    def close_file(self):
        pass

class FileWriter(FileHandler):  
    def __init__(self):
        self.file = None

    def open_file(self):   
        self.file = open("C:/Users/ypati/OneDrive/Desktop/Module/1-Assigement/Ganesh.txt", "w")
        print("File opened for writing.")

    def close_file(self):
        if self.file:
            self.file.close()
            print("File closed.")


writer = FileWriter()
writer.open_file()
writer.file.write("Ganesh Chaturthi vibes \n")
writer.close_file()'''
            
# 7. Write an abstract class Payment with an abstract method process_payment(). Implement in subclasses CreditCardPayment and PayPalPayment.
'''
from abc import ABC, abstractmethod

class Payment(ABC):
    def __init__(self, balance):
        self.balance = balance

    @abstractmethod
    def process_payment(self, amount):
        pass

class CreditCardPayment(Payment):
    def process_payment(self, amount):
        self.balance -= amount
        print("Amount will be credited from your Credit Card:", amount)
        print("Remaining Balance:", self.balance)

class PayPalPayment(Payment):
    def process_payment(self, amount):
        self.balance -= amount
        print("Amount will be credited from your PayPal:", amount)
        print("Remaining Balance:", self.balance)

credit_card = CreditCardPayment(1000)
paypal = PayPalPayment(500)

credit_card.process_payment(300)
paypal.process_payment(200)'''


# 8. Define an abstract class Logger with an abstract method log_message(). Implement file and console loggers.

from abc import ABC, abstractmethod
'''
class Logger(ABC):
    @abstractmethod
    def log_message(self, message):
        pass

class FileLogger(Logger):
    def log_message(self, message):
        with open("log.txt", "a") as file:
            file.write(message + "\n")
        print("Message logged to file.")

class ConsoleLogger(Logger):
    def log_message(self, message):
        print("Console log:", message)


file_logger = FileLogger()
console_logger = ConsoleLogger()

file_logger.log_message("This is a file log message.")
console_logger.log_message("This is a console log message.")'''


# 9. Create an abstract class Instrument with abstract method play(). Derive classes Piano and Guitar to implement play()

from abc import ABC, abstractmethod

'''class Instrument(ABC):
    @abstractmethod
    def play(self):
        pass

class Piano(Instrument):
    def play(self):
        print("Playing the piano 🎹")

class Guitar(Instrument):
    def play(self):
        print("Strumming the guitar 🎸")


p = Piano()
g = Guitar()

p.play()
g.play()
'''

# 10. Write an abstract class Database with abstract methods connect() and disconnect(). Implement subclasses for different databases.

'''class Database(ABC):
    @abstractmethod
    def connect(self):
        pass
    @abstractmethod
    def disconnect(self):
        pass

class Mysql(Database):
    def connect(self):
        print("DataBase Is connet to mysql")    

    def disconnect(self):
       print("DataBase Is diconnet to mysql")    

class Mogodb(Database):
    def connect(self):
        print("DataBase Is connet to Mongodb")    

    def disconnect(self):
       print("DataBase Is diconnet to Mongodb")    


c=Mysql()
c.connect()
c.disconnect()

d=Mogodb()
d.connect()
d.disconnect()'''

# 11. Define an abstract class Notification with an abstract method send(). Create subclasses for email and SMS notifications.

'''class Notification(ABC):
    @abstractmethod
    def send(self):
        pass

class Email(Notification):
    def send(self):
        print("Email send to the User......") 


class SMS(Notification):
    def send(self):
        print("SMS send to the User......") 


d=Email()
d.send()
c=SMS()
c.send()'''


# 12. Create an abstract class Shape with abstract methods area() and perimeter(). Implement in subclasses.
'''import math
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        area = self.length * self.width
        print("The area of rectangle:", area)

    def perimeter(self):
        peri = 2 * (self.length + self.width)
        print("The perimeter of rectangle:", peri)

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        area = math.pi * self.radius ** 2
        print("Area of Circle:", area)

    def perimeter(self):
        peri = 2 * math.pi * self.radius
        print("Perimeter of Circle:", peri)


r = Rectangle(34, 56)
r.area()
r.perimeter()

c = Circle(3)
c.area()
c.perimeter()'''

# 13. Write an abstract class Employee with an abstract method work(). Derive different employee types implementing work() differently.
'''
from abc import ABC, abstractmethod


class Employee(ABC):
    @abstractmethod
    def work(self):
        pass


class Manager(Employee):
    def work(self):
        print("Manager is managing the team and attending meetings.")


class Developer(Employee):
    def work(self):
        print("Developer is writing and debugging code.")

class Intern(Employee):
    def work(self):
        print("Intern is learning and assisting with tasks.")

employees = [Manager(), Developer(), Intern()]

for emp in employees:
    emp.work()
'''

# 14. Define an abstract class User with abstract methods login() and logout(). Implement subclasses AdminUser and GuestUser.

'''class User(ABC):
    @abstractmethod
    def login(self):
        pass
    @abstractmethod
    def logout(self):
        pass

class AdminUser(User):
    def __init__(self,admin):
        self.admin=admin
        
    def login(self):
        print(f"{self.admin } Admin Login....")    

    def logout(self):
        print(f" {self.admin} Admin Logout....")

class GuestUser(User):
    def __init__(self,guestUser):
        self.guestUser=guestUser

    def login(self):
        print(f" {self.guestUser} Guest Login....")

    def logout(self):
        print(f" {self.guestUser} Guest Logout....")

c=AdminUser("Yogesh")
c.login()
c.logout()
d=GuestUser("Gue")
d.login()
d.logout()
'''

# 15. Create an abstract class Transport with an abstract method move(). Implement subclasses Car and Bicycle

'''class Transport(ABC):
    @abstractmethod
    def move(self):
        pass

class Car(Transport):
    def __init__(self,bike):
        self.bike=bike

    def move(self):
        print(f"{self.bike} is the Model of Tvs")


class Bike(Transport):
    def __init__(self,car):
        self.car=car

    def move(self):
        print(f"{self.car} is the Model of Toyota")

c=Car("Apache")        
c.move()
c=Bike("Fortunater")        
c.move()'''

# 16. Write an abstract class Renderer with an abstract method render(). Create subclasses for 2D and 3D rendering.

'''from abc import ABC, abstractmethod

#
class Renderer(ABC):
    @abstractmethod
    def render(self):
        pass


class Renderer2D(Renderer):
    def render(self):
        print("Rendering in 2D... 📄")

class Renderer3D(Renderer):
    def render(self):
        print("Rendering in 3D... 🧊")


r2d = Renderer2D()
r3d = Renderer3D()

r2d.render()
r3d.render()'''

# 17. Define an abstract class Shape with abstract method draw(). Implement in subclasses with specific drawing logic.

'''
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def draw(self):
        pass


class Circle(Shape):
    def draw(self):
        print("Drawing a Circle 🟠")


class Square(Shape):
    def draw(self):
        print("Drawing a Square ⏹️")

class Triangle(Shape):
    def draw(self):
        print("Drawing a Triangle 🔺")


shapes = [Circle(), Square(), Triangle()]
for shape in shapes:
    shape.draw()
'''
# 18. Create an abstract class FileSystem with abstract methods read() and write(). Implement subclasses for local and cloud storage.

'''from abc import ABC, abstractmethod


class FileSystem(ABC):

    @abstractmethod
    def read(self):
        pass

    @abstractmethod
    def write(self, data):
        pass


class LocalStorage(FileSystem):

    def read(self):
        print("Reading data from Local Storage...")

    def write(self, data):
        print(f"Writing '{data}' to Local Storage...")


class CloudStorage(FileSystem):

    def read(self):
        print("Reading data from Cloud Storage...")

    def write(self, data):
        print(f"Uploading '{data}' to Cloud Storage...")

local = LocalStorage()
cloud = CloudStorage()

local.read()
local.write("Local file content")

cloud.read()
cloud.write("Cloud file content")'''


# 19. Write an abstract class Sensor with abstract method read_value(). Implement subclasses for temperature and pressure sensors.

'''from abc import ABC, abstractmethod

class Sensor(ABC):
    @abstractmethod
    def read_value(self):
        pass


class TemperatureSensor(Sensor):
    def read_value(self):
        print("Reading temperature: 25°C")


class PressureSensor(Sensor):
    def read_value(self):
        print("Reading pressure: 1013 hPa")

temp_sensor = TemperatureSensor()
pressure_sensor = PressureSensor()

temp_sensor.read_value()
pressure_sensor.read_value()'''

# 20. Define an abstract class Authenticator with abstract method authenticate(). Implement subclasses for password and biometric authentication.
'''
from abc import ABC, abstractmethod

class Authenticator(ABC):
    @abstractmethod
    def authenticate(self):
        pass

class Password(Authenticator):
    def __init__(self, password):
        self.password = password

    def authenticate(self):
        if self.password == "1234567":
            print("Password Match: Login Successful ✅")
        else:
            print("Access Denied ❌")

class BiometricAuth(Authenticator):
    def __init__(self, scan_result):
        self.scan_result = scan_result

    def authenticate(self):
        if self.scan_result == "match":
            print("Biometric authentication successful ✅")
        else:
            print("Biometric authentication failed ❌")


p1 = Password("1234")
p1.authenticate()

b1 = BiometricAuth("no_match")
b1.authenticate()'''

# ------------------------------------------------------------------- Assigement 3----------------------------------------------------------------

# 1. Create two classes, Cat and Dog, each with a method sound(). Call the method for objects of both classes.

'''class Cat:
    def sound(self):
        print("Cat sound Mauuuu...............")

class Dog:
    def sound(self):  
        print("Dog sound bauuuuu...........")   

c=Cat()
c.sound()
d=Dog()
d.sound()
'''

# 2. Write a class Shape with a method area(). Implement area() differently in subclasses Circle and Rectangle
'''import math
class Shape:
    def area(self):
        print("Area Of Circle")

class Circle(Shape):
    def __init__ (self,length,width):
        self.length=length
        self.width=width

    def area(self):
        super().area()    
        area=self.length*self.width
        print("Area of circle :",area)


class Rectangle(Shape):
    def __init__ (self,radius):
        self.radius=radius

    def area(self):
        rec= math.pi * (self.radius ** 2)  
        print("Rectangle of Area",rec)


obj=Circle(34,35)
obj.area()
c=Rectangle(6)
c.area()
    '''

# 3. Define a function that takes an object and calls its display() method, demonstrating polymorphism with different classes.

'''class Student:
    def display(self):
        print("I’m a Student ")

class Teacher:
    def display(self):
        print("I’m a Teacher ")

def show_display(obj):
    obj.display()


s = Student()
t = Teacher()


show_display(s)  
show_display(t)  '''


# 4. Create classes Car and Bike with a method start_engine(). Call the method polymorphically.-

'''class Car:
    def start_engine(self):
        print("Car is Start....")    

class Bike:
    def start_engine(Self):
        print("Bike is Start.....")


obj=Bike()
obj.start_engine()

d=Car()
d.start_engine()'''


# 5. Write a base class Employee with a method calculate_pay(). Override it in subclasses FullTimeEmployee and PartTimeEmployee.
'''class Employee:
    def __init__(self, name):
        self.name = name

    def calculate_pay(self):
        print("Employee in the office.....")


class FullTimeEmployee(Employee):
    def __init__(self, name, salary):
        super().__init__(name)
        self.salary = salary

    def calculate_pay(self):  
        print("Name of Employee:", self.name)
        print("Salary of Employee:", self.salary)


class PartTime(Employee):
    def __init__(self, name, hourly_rate, monthly_hours):  
        super().__init__(name)
        self.hourly_rate = hourly_rate
        self.monthly_hours = monthly_hours 

    def calculate_pay(self):
        total = self.hourly_rate * self.monthly_hours
        print("Name of Employee:", self.name)
        print("Total Salary of Part-Time Employee:", total)


f_emp = FullTimeEmployee("Ravi", 50000)
p_emp = PartTime("Neha", 200, 80)

f_emp.calculate_pay()
print()
p_emp.calculate_pay()
'''

# 6. Define two classes, Printer and Scanner, each with a method connect(). Use a single function to invoke connect() polymorphically.

'''class Printer:
    def connect(self):
        print("Printer connet to Desktop.....")


class Scanner:
    def connect(self):
      print("Scanner Connect to The Desktop")

def device_connect(device):
    device.connect()      


d=Printer()
c=Scanner()
device_connect(d)
device_connect(c)'''

# 7. Write a program where different classes implement a draw() method, and call it using a list of objects.

'''class Circle:
    def draw(self):
        print("Draw of Circle.....")


class Rectangle:
    def draw(self):
        print("Draw the Rectangle")


shapes = [Circle(), Rectangle()]


for shape in shapes:
    shape.draw()'''


# 8. Create a base class Bird with method fly(). Override fly() in subclasses Parrot and Penguin (one can’t fly).

'''class Bird:
    def fly(self):
        print("Bird can fly....")

class Parrot(Bird):
    def fly(self):
        super().fly()
        print("Parrot can fly....")

class Penguin(Bird):
    def fly(self):
        print("Penguins can't fly.... but they can swim ")


bird = Bird()
parrot = Parrot()
penguin = Penguin()

bird.fly()
print()
parrot.fly()
print()
penguin.fly()'''


# 9. Define classes Rectangle and Square, each with a method area(). Use polymorphism to compute area for both.
'''import math

class Shape:
    def area(self):
        print("Calculating area...")

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        area = self.length * self.width
        print("Area of Rectangle:", area)

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        area = math.pi * (self.radius ** 2)
        print("Area of Circle:", round(area, 2))


shapes = [Rectangle(10, 20), Circle(7)]

for shape in shapes:
    shape.area()
'''
# 10. Write classes Dog and Cat with methods make_sound(). Call them in a loop demonstrating polymorphism

'''class Dog:
    def make_sound(self):
        print("Souunnnd.......")

class Cat:
    def make_sound(self):
        print("Cat says mauuuuu............")


shapes=[Dog(),Cat()]

for shape in shapes:
    shape.make_sound()
'''

# 11. Create a base class Media with a method play(). Derive Audio and Video classes overriding play().

'''class Media:
    def play(self):
        print("Souund.......")


class Audio(Media):
    def play(self):
        super().play()
        print("Audio Sounnnnnnd......")

class Video(Media):
    def play(self):
        super().play() 
        print("Videoooooo .................") 

c=Video()
c.play()         '''


# 12. Define a class hierarchy for employees where calculate_bonus() method behaves differently in each subclass.

'''class Employee:
    def __init__(self, name, base_salary):
        self.name = name
        self.base_salary = base_salary

    def calculate_bonus(self):
       
        print(f"{self.name}'s bonus: No bonus for base employee class.")


class Manager(Employee):
    def calculate_bonus(self):
        bonus = self.base_salary * 0.2  
        print(f"{self.name}'s bonus (Manager): ₹{bonus}")


class Developer(Employee):
    def calculate_bonus(self):
        bonus = self.base_salary * 0.1  
        print(f"{self.name}'s bonus (Developer): ₹{bonus}")


class Intern(Employee):
    def calculate_bonus(self):
        bonus = self.base_salary * 0.05  
        print(f"{self.name}'s bonus (Intern): ₹{bonus}")


employees = [
    Manager("Aman", 90000),
    Developer("Yogesh", 60000),
    Intern("Riya", 20000)
]

for emp in employees:
    emp.calculate_bonus()
'''

# 13. Write a polymorphic function that accepts any shape object and calls its perimeter() method.


'''class Shape:
    def perimeter(self):
        print("Perimeter of shape")

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def perimeter(self):
        return 2 * (self.length + self.width)

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def perimeter(self):
        return 2 * 3.14 * self.radius

def print_perimeter(shape_obj):
    print("Perimeter:", shape_obj.perimeter())

rect = Rectangle(5, 10)
circle = Circle(7)

print_perimeter(rect)    
print_perimeter(circle)  '''


# 14. Create classes TextFile and ImageFile, each with a method open(). Demonstrate polymorphic behavior

'''class TextFile:
    def open(self):
        print("File Open:")

class ImaageFile:
    def open(self):
        print("Image Close....")


f=[TextFile(),ImaageFile()]        

for shape in f:
    shape.open()'''

# 15. Define an interface-like base class with a method serialize(). Implement it differently in subclasses.

'''from abc import ABC, abstractmethod
import json


class Serializable(ABC):
    @abstractmethod
    def serialize(self):
        pass


class User(Serializable):
    def __init__(self, username, age):
        self.username = username
        self.age = age

    def serialize(self):
        return json.dumps({'username': self.username, 'age': self.age})


class Product(Serializable):
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def serialize(self):
        return f"Product(name={self.name}, price={self.price})"


u = User("yogesh", 21)
p = Product("Laptop", 50000)


for item in [u, p]:
    print(item.serialize())
'''

# 16. Write a function that takes different payment method objects (e.g., CreditCard, PayPal) and calls pay().

'''class CreditCard:
    def pay(self):
        print("Credit Card payment .............")

class PayPal:
    def pay(self):
        print("PayPal Payment ...................")

class UPI:
    def pay(self):
        print("UPI Payment ...................")



def process_payment(payment_method):
    payment_method.pay()


a=CreditCard()
b=PayPal()
d=UPI()

process_payment(a)
process_payment(b)
process_payment(d)'''


# 17. Create classes Dog and Wolf with a method hunt(). Demonstrate polymorphism by calling hunt() on both.

'''class Dog:
    def hunt(self):
        print("Hunting of the pet ...........................")

class Wolf:
    def hunt(self):
        print("Wolf huntinnng...................")

def pet(pet_unt):
    pet_unt.hunt()


a=Dog()
b=Wolf()

pet(a)
pet(b)'''

# 18. Write a base class Instrument with a method play(). Override it in subclasses Piano and Guitar.


'''class Instrument :
    def play(self):
        print("Sound Og Muzice")

class Pinao(Instrument):
    def play(self):
        super().play()
        print("Pinao Sound")
class Guitar(Instrument):
    def play(self):
        super().play()
        print("Guiter sound ")

c=Guitar()
c.play()
'''

# 19. Create a list of different animal objects and call their move() method demonstrating polymorphism

'''class Dog:
    def move(self):
        print("Dog say bauuu.....")


class Cat:
    def move(self):
        print("Cat say Mauuu")


shapes = [Dog(), Cat()]


for shape in shapes:
    shape.move()'''


# 20. Define a base class Logger with a method log(). Implement it in subclasses FileLogger and ConsoleLogger differently.

'''class Logger:
    def log(self):
        pass

class FileLogger(Logger):
    def log(self):
        print("File is Open")     

class ConsoleLogger(Logger):
    def log(self):
        print("File is Close...") 


shapes=[FileLogger(),ConsoleLogger()]

for shape in shapes:
    shape.log()
'''

# ----------------------------------------------------- Assigement 4-----------------------------------------------------------

# 1. Create a class BankAccount with private attributes for balance and methods to deposit and withdraw money.

'''class BankAccount:
    def __init__(self,balance):
        self.__balance=balance

    def deposit(self,amount):
        amount+=self.__balance
        print("The money will be deposit",amount)
        print("Remaining Balance",self.__balance)

    def withdraw(self,ammount):
        ammount-=self.__balance
        print("Money will be withdraw",ammount)
        print("Remaing balance",self.__balance)


    def get_balance(self):
        print("Current balance:",self.__balance)
        
    def set_balance(self,balance):
        self.__balance=balance  

account = BankAccount(1000)
account.get_balance()          
account.deposit(500)           
account.withdraw(300)          

account.withdraw(200)         
account.set_balance(10000)     
account.get_balance()            
'''


# 2. Define a class Employee with private salary attribute and public methods to set and get the salary.

'''class Employee:
    def __init__(self,name,salary,desi):
        self.__name=name
        self.__salary=salary
        self.__desi=desi

    def get_name(self):
        print("Name:",self.__name)


    def set__name(self,name):
        self.__name=name        

    def get_salary(self):
       print("Salary :",self.__salary)

    def set_salary(self,salary):
        if salary > 30000:
            self.__salary=salary
            self.__desi="Senior Enginer"
        else:
            self.__salary=salary
            self.__desi="Junior Enginer"

    def get_desi(self):
        print("Designation",self.__desi)       

obj=Employee("Yogesh",20000,'Junior Engg')         
obj.get_name()
obj.get_salary()
obj.get_desi()

obj.set__name("Pritesh")
obj.set_salary(62000)


obj.get_name()
obj.get_salary()
obj.get_desi()'''

# 3. Write a class Car with private attributes for speed and fuel, and methods to safely update and retrieve them.

'''class Car:
    def __init__(self, speed, fuel):
        self.__speed = speed
        self.__fuel = fuel

    def get_speed(self):
        print("Speed of car:", self.__speed)

    def get_fuel(self):
        print("Fuel in car:", self.__fuel)

    def set_speed(self, speed, fuel):
        if speed > 30:
            self.__speed = speed
            self.__fuel = fuel
            print("Car is getting maximum fuel")
        else:
            self.__speed = speed
            print("Car is not getting much fuel")


c1 = Car(20, 40)
c1.get_speed()
c1.get_fuel()

c1.set_speed(50, 80)
c1.get_speed()
c1.get_fuel()

c1.set_speed(25, 30)
c1.get_speed()
c1.get_fuel()
'''

        
         
# 4. Create a class Student with private marks attribute and methods to add marks and get the average.
'''
class Student:
    def __init__(self, name, mark1, mark2, mark3):
        self.__name = name
        self.__mark1 = mark1
        self.__mark2 = mark2
        self.__mark3 = mark3

    def get_name(self):
        print("Name of student:", self.__name)

    def set_name(self, name):
        self.__name = name

    def get_mark(self):
        print("Marks of student:", self.__mark1, self.__mark2, self.__mark3)

    def set_mark(self, mark1, mark2, mark3):
        self.__mark1 = mark1
        self.__mark2 = mark2
        self.__mark3 = mark3

    def total(self):
        total = self.__mark1 + self.__mark2 + self.__mark3
        print("Total Marks:", total)

    def average(self):
        avg = (self.__mark1 + self.__mark2 + self.__mark3) / 3
        print("Average Marks:", round(avg, 2))


s = Student("Aman", 85, 90, 78)
s.get_name()
s.get_mark()
s.total()
s.average()


s.set_mark(88, 92, 81)
s.get_mark()
s.total()
s.average()'''


# 5. Define a class Product with private price and quantity attributes, and public methods to update and retrieve them.
'''class Product:
    def __init__(self, price, quantity):
        self.__price = price
        self.__quantity = quantity

    def set_price(self, price):
        self.__price = price

    def get_price(self):
        print("Price:", self.__price)

    def set_quantity(self, quantity):
        self.__quantity = quantity

    def get_quantity(self):
        print("Quantity:", self.__quantity)

p = Product(150, 10)
p.get_price()
p.get_quantity()

p.set_price(200)
p.set_quantity(15)

p.get_price()
p.get_quantity()'''


# 6. Write a class Account that encapsulates account number and balance, with controlled access through methods

'''class Account:
    def __init__(self,number,balance):
        self.__number=number
        self.__balance=balance

    def get_number(self):
        print("Account Number is :",self.__number)

    def get_balance(self):
        print(f"Balance of {self.__number } is  {self.__balance} ")     

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"₹{amount} deposited.")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"₹{amount} withdrawn.")
        else:
            print("Insufficient balance or invalid amount.")


a = Account("1234567890", 5000)
a.get_number()
a.get_balance()

a.deposit(1500)
a.get_balance()

a.withdraw(2000)
a.get_balance()

a.withdraw(10000)      '''



# 7. Create a class Person with private name and age attributes, with getter and setter methods.

'''class person:
    def __init__(self,name,age):
        self.__name=name
        self.__age=age

    def get_name(self):
        print("Person name",self.__name)

    def set_name(self,name):
        self.__name=name

    def get_age(self):
        print("Person Age",self.__age)

    def set_age(self,age):
        self.__age=age

ob=person("Yogesh",21)
ob.get_name()
ob.get_age()
ob.set_name("Aniket")
ob.set_age(21)
ob.get_name()
ob.get_age()  '''      
        

# 8. Define a class LibraryBook with private attributes for book ID and status (available/borrowed), and methods to change status.
'''
class LibraryBook:
    def __init__(self, book_id, status="available"):
        self.__book_id = book_id
        self.__status = status

    def get_book_id(self):
        return self.__book_id

    def get_status(self):
        return self.__status

    def borrow_book(self):
        if self.__status.lower() == "available":
            self.__status = "borrowed"
            print(f"Book ID {self.__book_id} has been borrowed.")
        else:
            print(f"Book ID {self.__book_id} is already borrowed.")

    def return_book(self):
        if self.__status.lower() == "borrowed":
            self.__status = "available"
            print(f"Book ID {self.__book_id} has been returned and is now available.")
        else:
            print(f"Book ID {self.__book_id} is already available.")

book = LibraryBook("B001")
print("Status:", book.get_status())
book.borrow_book()
print("Status:", book.get_status())
book.return_book()
print("Status:", book.get_status())
'''


