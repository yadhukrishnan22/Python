# data base creation

# for connecting python and my sql we need a package known as : pymysql

import pymysql

dbconnection = pymysql.connect(host='localhost', user='root', password='')

#cursor object in mysql?
# it is an object that is used to execute your sql command and also used to fetch datas from databse

mycursor = dbconnection.cursor()

sql = "create database CodeHub"
mycursor.execute(sql)
print("New database created")

