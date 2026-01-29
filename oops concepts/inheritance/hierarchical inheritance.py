# it is an inheritance in which a parent class is inherited with many sub classes

class Datas:
    def set_data(self, name, gender, phone):
        self.name = name
        self.gender = gender
        self.phone = phone

    def display_data(self):
        print("Name:", self.name)
        print("Gender:", self.gender)
        print("Phone:", self.phone)


class Doctor(Datas):
    def __init__(self,name, gender, phone, specialization, hospital_name):
        Datas.__init__(name, gender, phone)
        self.special = specialization
        self.hospital = hospital_name

    def display_doctor(self):
        print("Doctor Name", self.name)
        print("Gender:", self.gender)
        print("Phone:", self.phone)
        print("specialization:", self.special)
        print("hospital:", self.hospital)

class Engineer(Datas):
    def __init__(self,name, gender, phone, designation, company_name):
        Datas.__init__(name, gender, phone)
        self.desig = designation
        self.company_name = company_name

    def display_engineer(self):
        print("Engineer Name:", self.name)
        print("Gender:", self.gender)
        print("Phone:", self.phone)
        print("disignation:", self.desig)
        print("company name:", self.company_name)

obj = Doctor('Das', 'male',944698484, 'surgeon', 'welcare hospital')
obj2 = Engineer('yadu', 'male', 848484848, 'software engineer', 'IBM')
obj.display_doctor()
obj2.display_engineer()
