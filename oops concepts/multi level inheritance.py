# multi level inheritance

# it is a type of inheritance that inherits a class that has already inherited some other classes

# mobile - storage, color
# samsung - name
# galaxy - year, speed

# class Mobile:
#
#     def set_mobile(self, storage, color):
#         self.color = color
#         self.storage = storage
#
#     def display_mobile(self):
#         print("Mobile storage:", self.storage)
#         print("Mobile color:", self.color)
#
# class Samsung(Mobile):
#
#     def set_samsung(self, name):
#         self.name = name
#
#     def display_samsung(self):
#         print("Mobile name", self.name)
#
# class Galaxy(Samsung):
#
#     def set_galaxy(self, year, speed):
#         self.year = year
#         self.speed = speed
#
#     def display(self):
#         print("The Mobile Name:", self.name)
#         print("year:", self.year)
#         print("speed:", self.speed)
#         print("Mobile storage:", self.storage)
#         print("Mobile color:", self.color)
#
# obj = Galaxy()
# obj.set_mobile('500 GB', 'Lavender')
# obj.display_mobile()
# print()
# obj.set_samsung('S23')
# print()
# obj.set_galaxy('2023', '8GB')
# obj.display()
#

#with using constructor

# CEO - company name , ceo name
# manageer - managername, department, designation
# employee - employee name, employee id

class Ceo:
    def __init__(self, company_name, ceo_name):
        self.company = company_name
        self.ceo = ceo_name

    def display_ceo(self):
        print("Company name:", self.company)
        print("Ceo name:" , self.ceo)


class Manager(Ceo):
    def __init__(self,ceo_name, company_name, manager_name, department, designation):
        Ceo.__init__(ceo_name, company_name)
        self.manager = manager_name
        self.dept = department
        self.desig = designation

    def display_manager(self):
        print("Manager name:", self.manager)
        print("Department:", self.dept)
        print("Designation:", self.desig)

class Employee(Manager):
    def __init__(self,ceo_name, company_name, manager_name, department, designation, emp_name, emp_id):
        Manager.__init__(ceo_name, company_name, manager_name, department, designation)


        self.emp_name = emp_name
        self.emp_id = emp_id

    def display_employee(self):
        print("Company name:", self.company)
        print("CEO:", self.ceo)
        print("Manager name:", self.manager)
        print("Department name:", self.dept)
        print("Designation:", self.desig)
        print("Employee name:", self.emp_name)
        print("Employee id:", self.emp_id)

obj = Employee('raj', 'TCS', 'xys', 'aff', 'casf', 'safsf', 'fsfsf')
obj.display_employee()