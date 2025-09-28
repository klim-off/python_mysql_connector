
import mysql.connector  # For MySQL

mydb = mysql.connector.connect(host = "localhost", user="root",passwd="root")

mycursor = mydb.cursor()

mycursor.execute("show databases")

for database in mycursor:
    print(database)

