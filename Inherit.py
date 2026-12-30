class Person:
    def __init__(self, name, age):
        self.name=name
        self.age=age

    def display(self):
        print(f"\nName: {self.name}\nAge: {self.age}")
    
class Student(Person):
    def __init__(self,name,age,roll_no,mark):
        self.roll_no=roll_no
        self.mark=mark
        super().__init__(name,age)
    
    def display(self):
        super().display()
        print(f"\nRoll_no: {self.roll_no}\nMark: {self.mark}")

std1 = Student("Amruth", 23,121,80)
std1.display()


        

