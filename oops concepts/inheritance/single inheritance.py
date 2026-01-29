#class inheritance

# what is inheritance?
# in oops inheritance is the method of accessing properties and behaviour of another class. In another words a class
# is derived from an existing base class

# class Company:
#     def setvalues(self, companyname, location, email):
#         self.companyname = companyname
#         self.location = location
#         self.mail = email
#
#     def display(self):
#         print("Company name:", self.companyname)
#         print("location:", self.location)
#         print("email:", self.mail)
#
#
# class Employe(Company):                                             # here employee class inherits company class
#     def Employee_details(self, ename, eid, email, salary):
#         self.ename = ename
#         self.eid = eid
#         self.email = email
#         self.salary = salary
#
#
#     def Employee_display(self):
#         print("Employee name;", self.ename)
#         print("Employee id:", self.eid)
#         print("Employee email:", self.email)
#         print("Employee salary:", self.salary)
#         print("Company name:", self.companyname)
#         print("Company location:", self.location)
#         print("Company email", self.mail)
#
#     obj = Employe()
#     obj.setvalues('TCS' , 'kakanad' , 'tcs@gmail.com')
#     obj.Employee_details('yadu', '555', 'yadu@gmail.com', '50000')
#     obj.Employee_details()
#


# create a parent class doctor
# function - doctor details with values doc name, specialization, hospital name
# doctor_display
#
# create child class patient
# function - patient_details with arg patient name, id, age, gender
# patient_display

# class Doctor:
#
#     def doctor_detail(self, doc_name, specialization, hospital_name):
#         self.doc_name = doc_name
#         self.specialization = specialization
#         self.hospital_name = hospital_name
#
#
#     def display(self):
#         print("Doctor name:", self.doc_name)
#         print("Doctor specialization:", self.specialization)
#         print("Hospital name:", self.hospital_name)
#
#
# class Patient(Doctor):
#
#     def patient_details(self, pat_name, pat_id, age, gender):
#         self.pat_name = pat_name
#         self.pat_id = pat_id
#         self.age = age
#         self.gender = gender
#
#     def patient_display(self):
#         print("Patient name:", self.pat_name)
#         print("Patient id:" , self.pat_id)
#         print("Patient age:", self.age)
#         print("Patient gender:", self.gender)
#         print("Doctor name:", self.doc_name)
#         print("Doctor specialization:", self.specialization)
#         print("Hospital name:", self.hospital_name)
#
#
# obj = Patient()
# obj.doctor_detail('Rahul', 'surgeon', 'Welcare hospital')
# obj.display()
# print()
# obj.patient_details('yadu', '121', '22', 'male')
# obj.patient_display()


#with using constructor
#super function - which is a methods which is used to access the constructor of a parent class
# class Company:
#     def __init__(self, cname, cloc):
#         self.cname = cname
#         self.cloc = cloc
#
#     def company_display(self):
#         print("Company name:", self.cname)
#         print("Company location", self.cloc)
#
# class Employee(Company):
#     def __init__(self, cname, cloc, ename, eid, email):
#         super().__init__(cname, cloc)
#         self.ename = ename
#         self.eid = eid
#         self.email = email
#
#     def employee_display(self):
#         print("Employee name:", self.ename)
#         print("Employee id:", self.eid)
#         print("Employee emial:", self.email)
#         print("Company name:", self.cname)
#         print("Company location:", self.cloc)
#
# obj = Employee('TCS', 'Kakanad', 'yadu', 121, 'yadu@gmail.com')
# obj.employee_display()

































#
# 5 types
# single inheritance - It is an inheritance method in which a child class that inherits from a single parent class


# multiple inheritance
# multilevel inheritance
# hierarchical inheritance
# hybrid inheritance