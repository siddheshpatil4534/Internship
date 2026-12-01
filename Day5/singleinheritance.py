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