class Student():
    def __init__(self,name,roll_no,marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print(f"Name = {self.name}")
        print(f"Roll No = {self.roll_no}")
        print(f"Marks = {self.marks}")
        
class StudentManagementSystem():
    def __init__(self):
        self.studentlist = []

    def add_student(self,name,roll_no,marks):
        students = Student(name,roll_no,marks)
        self.studentlist.append(students)
        return True

    def display_students(self):
        for students in self.studentlist:
            students.display()

def main():
    system = StudentManagementSystem()
    system.add_student("siddhesh",38,100)
    system.display_students()

if __name__ == "__main__":
    main()




# 
class Student():
    def __init__(self,name,roll_no,marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print(f"Name = {self.name}")
        print(f"Roll No = {self.roll_no}")
        print(f"Marks = {self.marks}")
        
class StudentManagementSystem():
    def __init__(self):
        self.studentlist = []

    def add_student(self,name,roll_no,marks):
        students = Student(name,roll_no,marks)
        self.studentlist.append(students)
        return True

    def display_students(self):
        for students in self.studentlist:
            students.display()

    def find_student(self,roll_no):
        for student in self.studentlist:
            if student.roll_no == roll_no:
                student.display()
                return student

def main():
    system = StudentManagementSystem()
    system.add_student("sidd",38,100)
    system.display_students()
    system.find_student(38)


def main():
    system = StudentManagementSystem()
    
    # Adding students
    system.add_student("sidd", 38, 100)
    system.add_student("Alice", 39, 95)
    system.add_student("Bob", 40, 88)
    
    # Calling/displaying all students
    system.display_students()
    
    # Finding and calling a specific student
    system.find_student(39)

if __name__ == "__main__":
    main()



