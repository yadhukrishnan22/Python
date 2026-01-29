import pymysql
#
# db = pymysql.connect(host='localhost', user='root', password='', database='Student_management')
# mycursor = db.cursor()
#
# name = input("Enter the name")
# maths = int(input("Enter the maths score"))
# phy = int(input("Enter the phy score"))
# chem = int(input("Enter the chem"))
#
# data = "select student_name from Student_details"
# mycursor.execute(data)
# fetch = mycursor.fetchall()
#
# for i in fetch:
#     if name == i[0]:
#         sql = "update Student_details set maths_score = '%d', phy_score = '%d', chem_score = '%d' where student_name = '%s'"%(maths, phy, chem, name)
#         mycursor.execute(sql)
#         db.commit()
#         break
# else:
#     print("Person not found")
#

db = pymysql.connect(host='localhost', user='root', password='', database='Student_management')
mycursor = db.cursor()
school_name = input("Enter the schoolname")
department = input("Enter the department")

data = "select school_name, department from Student_details"
mycursor.execute(data)
fetch = mycursor.fetchall()

for i in fetch:
    if id == i[1] and department == i[2]:
        name = input("Enter the name")
        sql = "update Student_details set name = '%s where school_name = '%s' and department = '%s'"%(name, school_name, department)
        mycursor.execute(sql)
        db.commit()
        print("Updated Successfully")

else:
    print("Person not found")




