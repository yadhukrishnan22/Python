import pymysql

#delete using function
# create a function that takes three agruments database name, tb_name, id and if the id exist delete else print not found

def database_deletion(db_name, tb_name, id):

    db = pymysql.connect(host='localhost', user='root', password='', database=db_name)
    mycursor = db.cursor()

    data = f"select id from {tb_name}"
    mycursor.execute(data)
    fetch = mycursor.fetchall()

    for i in fetch:
        if id == i[0]:
            sql = f"delete from {tb_name} where id = {id} "
            mycursor.execute(sql)
            db.commit()
            print("person successfully deleted!!")
            break

    else:
        print("person not found")

# database_deletion('Employee_management', 'employee_details', 5)


# database update - database name, table , id , fields
# fields key value pair