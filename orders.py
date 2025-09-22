#!C:\python\python.exe
import cgi
import mysql.connector

print("content-type:text/html\n")
print("<html>")
print("<body>")
print("<h1>Order Successfully</h1")

data=cgi.FieldStorage()

name=data.getvalue("name")
phone=data.getvalue("phone")

print("<h2>",name,"</h2>")
print("<h2>",phone,"</h2>")

DB=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="waffle",
    port=3307

)

mycursor=DB.cursor()
sql="INSERT INTO orders(name, phone) VALUES (%s,%s)"
data=(name,phone)


mycursor.execute(sql,data)
DB.commit()



print("</body>")
print("</html>")

