# static variable -
# they are variables that are shared amoung all instances of a class
# they are defined inside a class and outside a method
# static variables are accessed using the class name

# dynamic variables -
# they are specific to each instances of a class
# they are defined within the method and can be vary between the data


# create a class employee
# static variable : company name, company email, location
# create employee() - salary, desig, name, phno
# display()


# class Employee:
#     company_name = 'TCS'
#     company_email = 'tcs@gmail.com'
#     location = 'Kakanad'
#
#     def create_employee(self, name, salary, desig, phone):
#         self.name = name
#         self.salary = salary
#         self.desig = desig
#         self.phone = phone
#
#     def display(self):
#         print("The Company name:", Employee.company_name) #static data
#         print("The Company email:", Employee.company_email)
#         print("The Company phone:", Employee.location)
#         print("The Employee name:", self.name)
#         print("The Employee salary:", self.salary)
#         print("The Employee designation:", self.desig)
#         print("The Employee phone:", self.phone)
#
# o = Employee()
# o.create_employee('Yadukrishnan', 100000, 'Software Engineer', 9400002929)
# o.display()
# print()
# o1 = Employee()
# o1.create_employee('xyz', 500000, 'Software tester', 830195645)
# o1.display()


# class constructors
# __init__ -
# special methods in python which is used for initializing new objects
# it is called automatically when a new instance of a class is created


























