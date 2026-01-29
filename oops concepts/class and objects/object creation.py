#  self key - that is used for making datas public or private

# class Laptop:
#
#     def setvalue(self, brand_name, ram, processor, color):
#
#         self.brand = brand_name
#         self.ram = ram
#         self.pro = processor
#         self.color = color
#
#     def printvalues(self):
#         print("The brand name is :", self.brand)
#         print("The ram is :", self.ram)
#         print("The processor is :", self.pro)
#         print("The color is :", self.color)
#
# obj = Laptop()
# obj.setvalue('hp', '8gb', 'intel', 'red')
# obj.printvalues()

# create a class bank
# create a function user details: username, accountnumber, email
# create a function view details
# create a function deposit with argument amount
# withdraw function to pass amount

# class Bank:
#
#     def userdetails(self, username, account_number, email):
#         self.user = username
#         self.acc_no = account_number
#         self.email = email
#         self.balance = 0
#
#     def deposit(self, amount):
#         self.balance += amount
#         print(amount, "deposited")
#
#     def withdraw(self, amount):
#         if amount > self.balance:
#             print("No sufficient balance:", self.balance)
#         elif amount <= self.balance:
#             self.balance -= amount
#             print("The current balance after withdrawing is:", self.balance)
#
#     def viewdetails(self):
#         print("account holder name:", self.user)
#         print("account number:", self.acc_no)
#         print("email:", self.email)
#
# obj = Bank()
# obj.userdetails('yadu', 30002, 'yadu@gmail.com')
# obj.viewdetails()
# obj.deposit(1000)
# obj.withdraw(1500)
# obj.withdraw(500)

# obj2 = bank()
# obj2.userdetails("xyz", 333333, 'sfs@gmail.com')

#create a class student with methods student details - name, id, dept, maths mark, phy mark, che
# total mark() - total mark of student
# display() - student details
# create 3 student details

class Student:

    def student_details(self, name, id , dept, maths_mark, phy_mark, che_mark):
        self.name = name
        self.id = id
        self.dept = dept
        self.maths = maths_mark
        self.phy = phy_mark
        self.che = che_mark

    def total_marks(self):
        total = 0
        total = self.maths + self.phy + self.che
        self.total = total

    def display(self):
        print("The student name is:", self.name)
        print("The student id :", self.id)
        print("The student department:", self.dept)
        print("The student mark in maths:", self.maths)
        print("The student mark in physics:", self.phy)
        print("The student mark in chemistry:", self.che)
        print("The student total mark", self.total)

obj = Student()
obj.student_details('yadu', 59, 'cse', 50, 50, 50)
obj.total_marks()
obj.display()
print()
obj2 = Student()
obj2.student_details('xyz', 60, 'cse', 70, 40, 70)
obj2.total_marks()
obj2.display()
print()
obj3 = Student()
obj3.student_details('aaa', 70, 'cse', 90, 80, 80)
obj3.total_marks()
obj3.display()


# static variable -
# they are variables that are shared amoung all instances of a class
# they are defined inside a class and outside a method
# static variables are accessed using the class name

# dynamic variables -
# they are specific to each instances of a class
# they are defined within the method and can be vary between the data




















































