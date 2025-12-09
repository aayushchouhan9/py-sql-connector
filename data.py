import mysql.connector as md 

myobj = md.connect(
    host="localhost",  
    user="root",
    password="",       
    database="college"
)

print("connection established successfully")

cursor = myobj.cursor()

id = int(input("enter id of student: "))
name = input("enter name of student: ")
roll_no = int(input("enter roll number of student: "))
email = input("enter email address of student: ")

sql = "INSERT INTO semester (id, name, roll_no, email) VALUES (%s, %s, %s, %s)"
val = (id, name, roll_no, email)

cursor.execute(sql, val)
myobj.commit()

print("Data inserted successfully!")

cursor.close()
myobj.close()
