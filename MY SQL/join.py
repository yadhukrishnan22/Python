#create a database product
# create two tables -
# product details - id, product name , price , product code
# customer details - id, customer name, customer product code, delivery address

import pymysql

def database_creation(dbname):
    db = pymysql.connect(host='localhost', user='root', password='')
    mycursor = db.cursor()
    sql = f"create database {dbname}"
    mycursor.execute(sql)
    print(f"database {dbname} created successfully")


def table_creation(tbname, dbname, *col):
    db = pymysql.connect(host='localhost', user='root', password='', database=dbname)
    mycursor = db.cursor()
    col_values = ','.join(col)
    sql = f"create table {tbname} ({col_values})"
    mycursor.execute(sql)
    print(f"Table {tbname} created successfully")


# database_creation("product")
table_creation('product details', 'product', 'id int auto_increment', 'productname varchar(50)', 'productcode varchar(100)', 'primary key(id)')


# db = pymysql.connect(host='localhost', user='root', password='', database='product')
# mycursor = db.cursor()
# id = int(input("Enter the id"))
# name = input("Enter the name")
# cus_code = input("Enter the code")
# add = input("Enter the address")
#
# sql = f"insert into customer_details(id, customer_name, cproduct_code, delivery_add) values(%d, '%s', '%s', '%s')"%(id, name, cus_code, add)
#
# mycursor.execute(sql)
# db.commit()
# print("Successfully inserted")

# db = pymysql.connect(host='localhost', user='root', password='', database='product')
# mycursor = db.cursor()
#
# sql = "select product_details.product_name, product_details.product_code, product_details.price, customer_details.customer_name, customer_details.cproduct_code, customer_details.delivery_address from product details inner join customer_details. on product_details.product_code = customer_details.cproduct_code"
# mycursor.execute(sql)
# data = mycursor.fetchall()
#
# for i in data:
#     print(i)























