import pymysql

# db = pymysql.connect(host='localhost', user='root', password='', database='Employee_management')
# mycursor = db.cursor()
# sql = 'create table employee_details(id int auto_increment, name varchar(20), email varchar(50), phone bigint(10), primary key(id))'
# mycursor.execute(sql)
# db.commit() #to save database

# create a database student management
# create a table inside student management with fields
# studentname, school_name, department, maths_score, phy_score, chem_score
# input datas from end user

# db = pymysql.connect(host='localhost', user='root', password='')
# mycursor = db.cursor()
# sql = 'create database Student_management'
# mycursor.execute(sql)
# print("Database created successfully")

# db = pymysql.connect(host='localhost', user='root', password='', database='Student_management')
# mycursor = db.cursor()
# sql = 'create table Student_details(student_name varchar(20), school_name varchar(40), department varchar(20), maths_score int, phy_score int, chem_score int)'
# mycursor.execute(sql)
# db.commit()
# print("Table created successfully")

#data insertion


# limit clause

db = pymysql.connect(host='localhost', user='root', password='', database='product')
mcursor= db.cursor()
# sql = "create table product_details (id int auto_increment, product_name varchar(30), product_code varchar(30), price bigint(10), primary key(id))"
sql1 = "create table customer_details(id int auto_increment, customer_name varchar(30), cproduct_code varchar(30), delivery_add varchar(50), primary key(id))"
mcursor.execute(sql1)

db.commit()
print("Table created successfully")




































