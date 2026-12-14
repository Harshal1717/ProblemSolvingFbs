import pickle

class Student:
    def __init__(self,rollNo,studentName):
        self.rollNo = rollNo
        self.studentName = studentName

    def getRoll(self):
        return self.rollNo
    
    def set(self,newRollNo):
        self.rollNo = newRollNo

    def getName(self):
        return self.studentName
    
    def setNewName(self,NewName):
        self.studentName = NewName

    def display(self):
        print(f'Roll Number = {self.rollNo}, Student Name = {self.studentName}')

    def __str__(self):
        return f"{self.rollNo}\t{self.studentName}"

s1= Student(101,"Harshal Borude")       
s2 = Student(102,"Swapnil Ware")
s3 = Student(103,"Anubhav Bhtakar")

s1.display()
s2.display()
s3.display()

f = open("StudentList4.dat",'wb+')
li = [str(s1),str(s2),str(s3)]
pickle.dump(li,f)
f.seek(0)
d = pickle.load(f)
for i in d:
    i.diplay()
 






# with open("StudentList3.txt",'w') as f: # Here you have to use parsing technique for storing oe diplaying data in txt or other file .
#     f.write(str(s1)) # Remember u have to use __str__() function .

# with open("StudentList3.txt",'r') as f:
#     d = f.read()
#     print(d)

#-------Pickling Method --------#
f= open("StudentList3.dat",'ab')
pickle.dump(s2,f)# pickle.dump store th object

f = open("StudentList3.dat",'rb+')
d = pickle.load(f)
d.display()

d1=pickle.load(f)
d1.display











        