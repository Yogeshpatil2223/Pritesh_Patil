open("C:/Users/ypati/OneDrive/Desktop/Module/1-Assigement/file1.txt",'w')



file=open("C:/Users/ypati/OneDrive/Desktop/Module/1-Assigement/file1.txt",'w')
file.write("Hello My name is Yogesh\nI am learn\n Python")


with open("C:/Users/ypati/OneDrive/Desktop/Module/1-Assigement/file1.txt",'w')as file:
    file.write("Welcome to")


with open("C:/Users/ypati/OneDrive/Desktop/Module/1-Assigement/file1.txt",'a')as file:
    file.write("PUNE....")    


with open("C:/Users/ypati/OneDrive/Desktop/Module/1-Assigement/file1.txt",'a')as file:
    file.writelines(["\n1Data1\n2Data2\n3Data3"])   

file=open("C:/Users/ypati/OneDrive/Desktop/Module/1-Assigement/file1.txt",'r')
print(file.read())


with open("C:/Users/ypati/OneDrive/Desktop/Module/1-Assigement/file1.txt",'r')as file:
   line=file.readlines()
print(line)