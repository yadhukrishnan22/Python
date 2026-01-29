import pymysql

db = pymysql.connect(host='localhost', user='root', password='', database='Student_management')
mycursor = db.cursor()

sql = 'alter table Student_details add (phone bigint(10), email varchar(30))'
mycursor.execute(sql)
db.commit()
print("Added successfully")



#update your total coloum

# import pymysql
#
# db = pymysql.connect(host='localhost', user='root', password='', database='Student_management')
# mycursor = db.cursor()
#
# data = "select * from Student_details"
# mycursor.execute(data)
# fetch = mycursor.fetchall()
#
# for i in fetch:
#     total = i[3] + i[4] + i[5]
#     sql = 'update Student_details set total = "%d"'%total
#     mycursor.execute(sql)
#     db.commit()


# sql = "alter table table-name drop coloumn coloumn-name"
# sql = "alter table table-name drop coloum col-name, drop coloumn col-name2 "
# sql = "alter table table-name rename coloumn old-col name to new col name datatype()"












