class Student:
    def __init__(self,studentName,marks):
        self.studentName = studentName
        self.marks = marks

    def getName(self):
        return self.studentName
    def setName(self,newStudentName):
        self.studentName =  newStudentName

    def getMarks(self):
         return self.marks
    
    def setMarks(self,newMarks):
        self.marks =  newMarks

    def display(self):
        print(f'Student Name = {self.studentName}, Student Marks = {self.marks}\n')

    def __str__(self):
            return f"{self.studentName}\t{self.marks}"


try :

        students = [Student("Harshal",89),Student("Yash",78),Student("Matrshal",80), Student("Anubhav",65)]

        n = len(students)

        for i in range(n):
            min = i
            for j in range(i+1,n):
                if students[j].marks < students[min].marks:
                    min = j
            students[i],students[min] = students[min],students[i]

        with open("StudentMarks.txt",'w') as f:
             for m in students:
                  f.write(f"{m.studentName} {m.marks}")


except FileNotFoundError:
     print("File not found")
except Exception as e:
     print("error",e)
             
    
            
        

