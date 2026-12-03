
import mysql.connector
from mysql.connector import Error

# try:
#     connection = mysql.connector.connect(
#         host="localhost",
#         user="root",
#         password="12345678",
#         database="EmployeeDB"
#     )
#     if connection.is_connected():
#         cursor = connection.cursor()
        #insert_query="INSERT INTO Employees(FirstName, LastName, Email, Salary, Gender, DepartmentID)VALUES('Rohit','sharma','rrohit@gmail.com',123456,'M',6)"
        # '''insert_query=""" INSERT INTO departments
        #         (departmentid,departmentname, location)
        #         VALUES(%s,%s,%s)"""
        # values=("7","comp","delhi")'''
# adding multiple queries
#         insert_query=""" INSERT INTO departments
#                 (departmentid,departmentname, location)
#                 VALUES(%s,%s,%s)"""
#         values=[
#                     ("8","AIML","delhi"),
#                     ("9","ML","Mumbai"),
#                     ("10","DS","Pune")
#         ]

        


#         cursor.executemany(insert_query,values)
#         connection.commit()



# update a row 
try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="12345678",
        database="EmployeeDB"
    )
    if connection.is_connected():
        cursor = connection.cursor()
        # query = "UPDATE employees SET LastName = 'koli' where FirstName = 'Rahul' "
        # parent_query="DELETE FROM employee_project WHERE  EmployeeID =1" 
        # cursor.execute(parent_query)
        # connection.commit()
        # query="DELETE FROM employees WHERE FirstName='Rahul'"
        # cursor.execute(query)
        # connection.commit()


        # query=("SELECT * FROM departments where location='delhi")
        # cursor.execute(query)
        # myresult=cursor.fetchall()
        # for data in myresult:
        #     print(data)

        

        cursor.execute("""SELECT e.FirstName , ep.EmployeeID
                       FROM employees e
                       INNER JOIN employee_project ep
                       ON e.EmployeeID =ep.EmployeeID""")
        myresult=cursor.fetchall()
        for data in myresult:
            print(data)


        cursor.execute("Select * from employees order by firstname")
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)


except Error as e:
    print(f"Error Occured - {e}")

finally:
    if 'cursor' in locals() and cursor is not None:
         cursor.close()
    if 'connection' in locals() and connection.is_connected():
         connection.close()
         print("My sql connection is closed")

# cursor.execute(query)
# connection.commit