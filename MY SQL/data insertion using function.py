import pymysql

def data_insertion(tb_name, db_name, **kwargs):

    db = pymysql.connect(host='localhost', user='root', password='', database=db_name)
    mycursor = db.cursor()
    key = ','.join(kwargs.keys())
    value = ','.join(f"'{i}'" if not str(i).isdigit() else str(i) for i in kwargs.values())

    sql =f"insert into {tb_name}({key}) values ({value})"
    mycursor.execute(sql)
    db.commit()

    print(sql)


data_insertion('Employee_details', 'Employee_management', name='yadu', email='yadu@gmail.com', phone=897079979797)

#delete using function
# create a function that takes three agruments database name, tb_name, id and if the id exist delete else print not found