#parent class 1
class Person:
    def person_info(self,name,age):
        print('Inside person class')
        print('Name: ',name, 'Age:', age)

#parent class 2
class Company:
    def company_info(self,c_name,location):
        print('Inside company class')
        print('Company name: ',c_name,'Company location: ',location)

#child class
class Employee(Person,Company):
    def employee_info(self,salary,skill):
        print('Inside employee class')
        print("Employee salary: ",salary, "skills: ",skill)

#Create object of Employee
emp = Employee()

#Access person's and company's info using employee info

emp.person_info("Siddhesh", 20)
emp.company_info("Google","Mumbai")
emp.employee_info(100000,"Model_Upgration")


