# hybrid inheritance
# it is the combination of single, multiple, hierarchical, multilevel

# university - university_name, location
# college - college_name, college email
# branch - branch name
# student - student name, rolling

# class University:
#     def __init__(self, uni_name, location):
#         self.uni_name = uni_name
#         self.location = location
#
#     def display_uni(self):
#         print("University name:", self.uni_name)
#         print("Location:", self.location)
#
#
# class College(University):
#     def __init__(self,uni_name, location, college_name, college_email):
#         University.__init__(self, uni_name, location)
#         self.college_name = college_name
#         self.college_email = college_email
#
#     def display_college(self):
#         print("College name:", self.college_name)
#         print("College Email:", self.college_email)
#
# class Branch(University):
#     def __init__(self,uni_name, location, branch_name):
#         University.__init__(self, uni_name, location)
#         self.branch_name = branch_name
#
#     def display_branch(self):
#         print("Branch name:", self.branch_name)
#
# class Student(College, Branch):
#     def __init__(self,uni_name, location, college_name, college_email, branch_name, student_name, roll_no):
#         College.__init__(self, uni_name, location, college_name, college_email)
#         Branch.__init__(self, uni_name, location,branch_name)
#         self.student_name = student_name
#         self.roll_no = roll_no
#
#     def display_student(self):
#         print("University name:", self.uni_name)
#         print("location:", self.location)
#         print("College Name:", self.college_name)
#         print("College Email:", self.college_email)
#         print("Branch name:", self.branch_name)
#         print("Student name:", self.student_name)
#         print("Student Roll no:", self.roll_no)
#
#
# obj = Student('KTU', 'Cherthala', 'CEC', 'cec@gmail.com', 'CSE', 'yadu', '059')
# obj.display_student()


































