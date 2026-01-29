# data base creation

# for connecting python and my sql we need a package known as : pymysql

import pymysql

db = pymysql.connect(host='localhost', user='root', password='', database='product')

#cursor object in mysql?
# it is an object that is used to execute your sql command and also used to fetch datas from databse

mycursor = db.cursor()
idd = int(input("Enter the id"))
name = input("Enter the name")
gmail = input("Enter the email")
number = int(input("Enter the phone number"))

sql = "insert into Employee_details(id, name, email , phone) values(%d, '%s', '%s', %d)"%(idd, name, gmail, number)
mycursor.execute(sql)
db.commit()


# db = pymysql.connect(host='localhost', user='root', password='', database='Student_management')
# mycursor = db.cursor()

# name = input("Enter the student name")
# school = input("Enter the student school")
# department = input("Enter the student department")
# maths = int(input("Enter the maths score"))
# phy = int(input("Enter the physics score"))
# chem = int(input("Enter the chemistry score"))
#
# sql = "insert into Student_details(student_name, school_name, department, maths_score, phy_score, chem_score) values ('%s', '%s', '%s', %d, %d, %d)"%(name, school, department, maths, phy, chem)
#
# mycursor.execute(sql)
# db.commit()
# print("Details entered successfully")


# select query in my sql

# complete table selection





