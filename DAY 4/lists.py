# student_list = ["Alice", "Bob", "Charlie", "David", "Eva"]
# '''
# print(student_list)
# print(student_list[2]) 
# student_list[2] = "Carol"
# print(student_list)
# '''

# '''for student in student_list:
#     print(student)'''


# Employees = ["Ajay", "Ravi", "Sita", "John", "Mary"]

# '''for employee in Employees:
#     print(employee)'''

# Employees.append("Rahul")
# Employees.insert(2, "Anita")
# Employees.remove("John")
# del Employees[1]
# print(Employees)


student_1 = {
    "name": "Alice",
    "age": 20,
    "gender": "Female",
    "roll": 12
}

# print(student_1)

# roll  = student_1["name"]
# print(roll)

# roll_get = student_1.get('name')
# print(roll_get)

# student_1["age"] = 21

# print(student_1["age"])
# allKeys = student_1.keys()
# print(allKeys)

# allValues = student_1.values()
# print(allValues)

# allItems = student_1.items()
# print(allItems)


# for x in student_1.keys():
#     print(x)

# for y in student_1.values():
#     print(y)

# for z in student_1.items():
#     print(z)
# Q1. Create a new dictionary

employees = {
    "emp_id": 101,
    "emp_name": Rahul,
    "emp_age": 25,
    "emp_salary": 50000,
    "emp_department": "IT",
    "emp_city": "Mumbai"
}

# Q2. Add new key value pair

employees["emp_joining"] = 2025

# Q3. Print employee data

# print("Employee Data")
# print(employees)

# # Q4. Print all keys

# print("All Keys")
# print(employees.keys())

# # Q5. Print all values

# print("All Values")
# print(employees.values())

# # Q6. Print keys one by one

# print("Keys One by One")
# for key in employees:
#     print(key)

# # Q7. Print values one by one

# print("Values One by One")
# for value in employees.values():
#     print(value)

print(employees["emp_name"])
