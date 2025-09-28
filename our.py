
import mysql.connector  # For MySQL

mydb = mysql.connector.connect(host = "localhost", user="root",passwd="root",database="klimov")
mycursor = mydb.cursor()

mycursor = mydb.cursor()

mycursor.execute("select * from student ")

result = mycursor.fetchall()

for i in result:
    print(i)

