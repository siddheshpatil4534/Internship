
import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="12345678",
        database="EmployeeDB"
    )
    if connection.is_connected():
        cursor = connection.cursor()
        #insert_query="INSERT INTO Employees(FirstName, LastName, Email, Salary, Gender, DepartmentID)VALUES('Rohit','sharma','rrohit@gmail.com',123456,'M',6)"
        '''insert_query=""" INSERT INTO departments
                (departmentid,departmentname, location)
                VALUES(%s,%s,%s)"""
        values=("7","comp","delhi")'''
# adding multiple queries
        insert_query=""" INSERT INTO departments
                (departmentid,departmentname, location)
                VALUES(%s,%s,%s)"""
        values=[
                    ("8","AIML","delhi"),
                    ("9","ML","Mumbai"),
                    ("10","DS","Pune")
        ]

        


        cursor.executemany(insert_query,values)
        connection.commit()
except Error as e:
    print(f"Error Occured - {e}")

finally:
    if 'cursor' in locals() and cursor is not None:
        cursor.close()
    if 'connection' in locals() and connection.is_connected():
        connection.close()
        print("My sql connection is closed")


