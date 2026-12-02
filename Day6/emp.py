class Employee():
    def __init__(self,name,emp_id, experience,):
        self.name = name
        self.emp_id = emp_id
        self.experience = experience

    def display(self):
        print(f"Name = {self.name}")
        print(f"Employee ID = {self.emp_id}")
        print(f"Experience = {self.experience}")
        
class EmployeeManagementSystem():
    def __init__(self):
        self.employeelist = []

    def add_employee(self,name,emp_id,experience):
        employee = Employee(name,emp_id,experience)
        self.employeelist.append(employee)
        return True

    def display_employees(self):
        for employee in self.employeelist:
            employee.display()

    def find_employee(self,emp_id):
        for employee in self.employeelist:
            if employee.emp_id == emp_id:
                employee.display()
                return employee
            
    def modify_employee(self,emp_id,new_name,new_experience):
        for employee in self.employeelist:
            if employee.emp_id == emp_id:
                employee.name = new_name
                employee.experience = new_experience
                print(f"Employee with ID {emp_id} has been modified.")
                return True
        print(f"Employee with ID {emp_id} not found.")
        return False

def main():
    system = EmployeeManagementSystem()

    system.add_employee("Atharva",31,'10yrs')
    system.add_employee("Sidd", 38, '9yrs')
    system.add_employee("john",22, '7yrs')
    # system.display_employees()
    system.find_employee(int(input(f"Enter an employee ID: ")))

    system.modify_employee(int(input(f"Enter an employee ID to modify: ")), input(f"Enter new name: "), input(f"Enter new experience: "))   
    

if __name__ == "__main__":
    main()