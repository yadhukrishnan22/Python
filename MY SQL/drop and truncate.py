import pymysql

db = pymysql.connect(host='localhost', user='root', password='', database='product')
mycursor = db.cursor()
# sql = "truncate table customer_details"
sql = "drop table customer_details"
mycursor.execute(sql)
db.commit()
print("Successfully deleted")