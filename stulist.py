class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)


s1 = Student("Shweta", [80, 85, 90])

print("Name:", s1.name)
print("Marks:", s1.marks)
print("Average:", s1.average())