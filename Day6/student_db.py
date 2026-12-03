import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="12345678",
        database="university_db"
    )
    if connection.is_connected():
        cursor = connection.cursor()
        # insert_query = "INSERT INTO students (student_id, student_name, gender, city, dept_id, admision_yr) VALUES (%s, %s, %s, %s, %s, %s)"
        # values = ("115", "Atharva", "Male", "Pune", "10", "2026")
        
        # '''insert_query=""" INSERT INTO students
        #               (student_id,student_name,gender,city,dept_id,admision_yr)
        #               VALUES(%s,%s,%s,$s,$s,$s)"""
        #       values=("115,"Atharva","male","Pune","10","2026")'''
      #adding multiple queries
        # insert_query=""" INSERT INTO Department
        #               (dept_id,dept_name,hod)
        #               VALUES(%s,%s,%s)"""
        # values=[
        #                  ("11","St","Om"),
        #                  ("12","TI","MO"),
        #                  ("13","SBI","TO") 
        #     ]
# # update query
#         query="update students set city = 'lol' where student_id = 101"


#select all Q
        cursor.execute("SELECT *  from students")
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)

#joins 
        cursor.execute("""SELECT s.student_name, d.dept_name
                    FROM students s
                    INNER JOIN Department d
                    ON s.dept_id = d.dept_id""")
        myresult = cursor.fetchall()
        for data in myresult:
            print("--------------------------inner join-----------------------")
            print(data)

# order by 
        cursor.execute("select * from students order by student_name") 
        myresult=cursor.fetchall()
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