class Student:
    def __init__(self, name, age, cgpa):
        self.name = name
        self.age = age
        self.cgpa = cgpa

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}, CGPA: {self.cgpa}")


student1 = Student("John", 20, 3.5)
student2 = Student("Jane", 21, 3.8)

student1.display_info()
student2.display_info()
