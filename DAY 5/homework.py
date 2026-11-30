#create a student dictionary to store a student's details:
#i) Display the complete dictionary.
#ii) Write a program to display the student's age using the key Age.

student = {
    "Name": "Shweta Powar",
    "Age": 20,
    "Branch": "Information Technology",
}
print("Student Details:", student)
print("Student Age:", student["Age"])



#Create a dictionary named products with the following data:
#i) display the price of Mouse.
#ii) update price of keyboard to 1200
products = {
    "Laptop": 50000,
    "Mouse": 500,
    "Keyboard": 1000
}
print("Mouse Price:", products["Mouse"])
products["Keyboard"] = 1200

print("Updated Products:", products)


#.Write a function calculate_grade() that accepts marks and returns:
def calculate_grade(marks):

    if marks >= 90:
        return "A"

    elif marks >= 75:
        return "B"

    elif marks >= 50:
        return "C"

    else:
        return "F"


marks = int(input("Enter marks: "))

grade = calculate_grade(marks)

print("Grade:", grade)


#Write a function reverse_number() that accepts an integer and returns the reversed number.
num=123
num_rev=0
while num>0:
    digit=num%10
    num_rev=num_rev*10+digit
    num=num//10
print("The reversed number is:", num_rev) 
