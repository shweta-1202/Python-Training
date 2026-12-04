class Person:
    
    dept =  "IT"

    def __init__(self,name,age):
        self.name = name
        self.age = age 

    def getAge(self):
        return self.age

p1 = Person("Shweta", 21)
p2 = Person("Aryan",20)
p3 = Person("Abhinav", 20)


p1_name = p1.name
print(p1_name)

age_p1 = p1.getAge()
print(age_p1)

print(p1.dept)


