class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
   
    def show_details(self):
        print("Name=",self.name)
        print("Marks=",self.marks)

s1=Student("Ram prasad",92)
s1.show_details()
s2=Student("Hari bahadur",88)
s2.show_details()
s3=Student("Raju Kumar",90)
s3.show_details()
