# import pymysql
#
# db = pymysql.connect(host='localhost', user='root', password='', database='Employee_management')
#
# mycursor = db.cursor()
#
# id = int(input("Enter the id"))
#
# data = "select id from Employee_details"
# mycursor.execute(data)
# fetch = mycursor.fetchall()
#
# for i in fetch:
#     if id == i[0]:
#         sql = "delete from Employee_details where id = '%d'"%id
#         mycursor.execute(sql)
#         db.commit()
#         print("Deleted successfully")
#         break
# else:
#     print("Person not found")

#write sql query to delete student details using student name

import pymysql

db = pymysql.connect(host='localhost', user='root', password='', database='Employee_management')

mycursor = db.cursor()

data = "select name from Employee_details"
mycursor.execute(data)
fetch = mycursor.fetchall()

name = input("Enter the name")

for i in fetch:
    if name == i[1]:
        sql = "delete from Employee_details where name = '%s'"%name
        mycursor.execute(sql)
        db.commit()
        print("Deleted successfully")

else:
    print("Person not found")






