#Conversion of temp
'''celsius = float(input("Enter the temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print(f"{celsius}°C is equal to {fahrenheit}°F") '''


#conversion using function
'''def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

ans = celsius_to_fahrenheit(0)
print(ans)'''

#Area of circle
'''def area_circle(radius):
    return 3.14*(radius**2)

print(area_circle(5))  '''

#Simple Interest
'''principal = float(input("Enter the principal amount: "))
time = float(input("Enter the time in years: "))
def simple_interest(principal, time, rate=5):
    return (principal * time * rate) / 100

print(simple_interest(principal, time))'''


'''country_capitals = {
    "USA": "Washington, D.C.",
    "Canada": "Ottawa",
    "India": "New Delhi",
    "Japan": "Tokyo",
    "Nepal": "Kathmandu"
}

print(country_capitals.keys())
print(country_capitals.values())
print(country_capitals.items())


def get_capital(country_capitals, country):
 capital = country_capitals.get(country)
 print(capital)
 
 get_capital(country_capitals, "India")'''
 
 
student_1={
    "name": "Shweta powar",
    "age": 20,
    "roll_number": 240

 }
print(student_1.get("name"))