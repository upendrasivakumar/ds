# 1: Student System
class Student:
    school_name = "XYZ School"

    def set_details(self):
        self.name = "Vamsi"
        self.marks = 85

    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("School Name:", Student.school_name)

s1 = Student()

s1.set_details()
s1.display()

# 2: Employee System
class Employee:
    company = "Infosys"

    def set_data(self):
        self.name = "Ravi"
        self.salary = 20000

    def increase_salary(self):
        self.salary = self.salary + 5000

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Company:", Employee.company)

e1 = Employee()

e1.set_data()
e1.increase_salary()
e1.display()

# 3: Mobile System
class Mobile:

    brand = "Apple"

    def set_details(self):
        self.model = "iPhone 14"
        self.price = 80000

    def discount(self):
        self.price = self.price - (self.price * 10 / 100)

    def show_details(self):
        print("Brand:", Mobile.brand)
        print("Model:", self.model)
        print("Price:", self.price)

m1 = Mobile()

m1.set_details()
m1.discount()
m1.show_details()