#table selection
#
# import pymysql
#
# db = pymysql.connect(host='localhost', user='root', password='', database='Employee_management')
# mycursor = db.cursor()
#
# sql = "select * from Employee_details"
# mycursor.execute(sql)
# data = mycursor.fetchall()
#
# for i in data:
#     li = list(i)
#
#     print("id:", li[0])
#     print("name:", li[1])
#     print("gmail:", li[2])
#     print("phone:", li[3])
#     print()



# selection using where clause

# import pymysql
#
# db = pymysql.connect(host='localhost', user='root', password='', database='Employee_management')
# mycursor = db.cursor()
# id = int(input("id"))
# sql = "select * from Employee_details where id = %d" %id
# mycursor.execute(sql)
# data = mycursor.fetchone()
# print(data)

# select student details using department

import pymysql

# db = pymysql.connect(host='localhost', user='root', password='', database='Student_management')
# mycursor = db.cursor()
#
# dept = input("Enter the department name")
#
# sql = "select * from Student_details where department = '%s'"%dept
#
# mycursor.execute(sql)
# data = mycursor.fetchall()
# print(data)


#limit clause

# db = pymysql.connect(host='localhost', user='root', password='', database='Employee_management')
# mycursor = db.cursor()
# lim = int(input("Enter the limit"))
# sql = "select * from Employee_details Limit %d"%lim
#
# mycursor.execute(sql)
# data = mycursor.fetchall()
# print(data)


# database updation


