import pymysql

# db = pymysql.connect(host='localhost', user='root', password='', database='Employee_management')
#
# mycursor = db.cursor()
#
# name = input("Enter the name")
# id = int(input("Enter the id"))
# sql = "update Employee_details set name = '%s' where id = '%d'"%(name, id)
#
# mycursor.execute(sql)
# db.commit()
# print("Updated Successfully")


# update student table maths score, phy score, and che score using student name

db = pymysql.connect(host='localhost', user='root', password='', database='Student_management')
mycursor = db.cursor()

name = input("Enter the name")
maths = int(input("Enter the maths marks"))
phy = int(input("Enter the phy marks"))
chem = int(input("Enter the chem marks"))
sql = "update Student_details set maths_score = '%d', phy_score = '%d', chem_score = '%d' where student_name = '%s'"%(maths, phy, chem, name)

mycursor.execute(sql)
db.commit()
print("Data updated successfully")









