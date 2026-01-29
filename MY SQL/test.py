import pymysql

class My_sql:

    def database_create(self, db_name):
        db = pymysql.connect(host='localhost', user='root', password='')
        mycursor = db.cursor()

        sql = f'create database {db_name}'
        mycursor.execute(sql)
        print("Database created successfully!")


    def table_create(self, tb_name, db_name, *args):
        db = pymysql.connect(host='localhost', user='root', password='', database=db_name)
        mycursor = db.cursor()

        set_values = ','.join(f"{i}" for i in args)
        sql = f"create table {tb_name}({set_values})"
        mycursor.execute(sql)
        db.commit()
        print("Table created successfully")


    def insert_data(self, tb_name, db_name, **kwargs):
        db = pymysql.connect(host='localhost', user='root', password='', database=db_name)
        mycursor = db.cursor()

        col_values = ','.join(f"{key}" for key in kwargs.keys())
        data_values = ','.join(f"'{value}'" if not str(value).isdigit() else f"{value}" for value in kwargs.values())
        sql = f"insert into {tb_name}({col_values}) values({data_values}) "
        print(sql)
        mycursor.execute(sql)
        db.commit()
        print("Data inserted successfully!")













    def update_table(self, tb_name, db_name, id, **kwargs):
        db = pymysql.connect(host='localhost', user='root', password='', database=db_name)
        mycursor = db.cursor()

        set_values = ','.join(f"{key}='{value}'"if not str(value).isdigit() else f"{key}={value}"for key,value in kwargs.items())
        sql = f"update {tb_name} set {set_values} where id={id}"
        print(sql)
        mycursor.execute(sql)
        db.commit()
        print("Updated successfully")


    def table_drop(self, tb_name, db_name):
        db = pymysql.connect(host='localhost', user='root', password='', database=db_name)
        mycursor = db.cursor()

        sql = f"drop table {tb_name}"
        mycursor.execute(sql)
        db.commit()
        print("Table deleted successfully")


    def database_drop(self, db_name):
        db = pymysql.connect(host='localhost', user='root', password='', database=db_name)
        mycursor = db.cursor()

        sql = f"drop database {db_name}"
        mycursor.execute(sql)
        db.commit()
        print("database deleted successfuly")

    def delete_table(self, tb_name, db_name):
        db = pymysql.connect(host='localhost', user='root', password='', database=db_name)
        mycursor = db.cursor()

        sql = f"truncate table {tb_name}"
        mycursor.execute(sql)
        db.commit()
        print("Values deleted")


obj = My_sql()
# obj.database_create("School")
# obj.table_create('Student', 'School','id int(5), name varchar(30), age int(2), std varchar(10), primary key(id)')
# obj.insert_data('Student', 'School',id=2, name='Manu', age=18, std='10th')
obj.update_table('Student', 'School',  1, name='Hari', std='11th')
# obj.delete_table('Student', 'School')
# obj.table_drop('Student', 'School')