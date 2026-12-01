#Single Inheritance

class Animal():

    def getName(self):
        pass
    def getNoOfLegs(self):
        pass

class Dog(Animal):
    def __init__(self,name,Legs):
        self.name=name
        self.Legs=Legs

    def getName(self,name):
        return name
    
    def getNoOfLegs(self,Legs):
        return Legs
    

name=str(input("Enter a name:"))
Legs=4
 
n=Dog(name,Legs)
d_name=n.getName(name)
d_Legs=n.getNoOfLegs(Legs)

print("Name of Dog is:",d_name)
print("No of legs:",d_Legs)




# USE of Superkeyword

class Company():
    def get_Company_name(self):
        print("In parent class company")
        return 'Amazone'

class Employee(Company):
    def info(self):
        # calling the supercalss method using super() func
        c_name = super().get_Company_name()
        print("Atharva works at: ",c_name)

#Creating obj of a child class
emp = Employee()
emp.info()
emp.get_Company_name()   