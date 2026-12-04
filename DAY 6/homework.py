# 1. Create a class named as Dog 
class Dog:
    def __init__(self,name,breed):
        self.name = name
        self.breed = breed

    def GetDogInfo(self):
        print(f'The Dogs name is {self.name} and it is of breed {self.breed}')

# Send its name and breed as parameters to object and print . 
# Create 5 objects of dog class and print values .

dog_1 = Dog("Max","Golden Retriever")
dog_1.GetDogInfo()      

dog_2 = Dog("Steve","Beagle")
dog_2.GetDogInfo()      


dog_3 = Dog("Mike","Pug")
dog_3.GetDogInfo()      


dog_4 = Dog("Dustin","German Shepherd")
dog_4.GetDogInfo()      


dog_5 = Dog("Lucas","Labrador")
dog_5.GetDogInfo()      


    


# 2. Create a class Car . Initialize its attributes - name, brand, color, year 
#       Print all details and if year is less than 2000 print “ {car name } should go in scrap 


class Car:
    def __init__(self,name,brand,color,year):
        self.name=name
        self.brand = brand
        self.color  = color
        self.year = year

    def GetInfo(self):

        print(f'Your name is {self.name} and your car is of brand {self.brand} and its year is {self.year} it is of color {self.color}' )


        if self.year <=2000:
            print("Your Car is nor more under maintainable condition. It needs to go to the ScrapYard")
        else:
            print("Your car is in perfect quality ccondition")


car_1 = Car("Shweta","BMW","Black",2000)
car_1.GetInfo()

car_2 = Car("Dev","Corvette","Black",2005)
car_2.GetInfo()