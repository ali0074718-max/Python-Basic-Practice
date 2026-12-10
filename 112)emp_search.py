def search_employee(employees):
    search_name = input("Enter employee name: ")
    found = False

    for employee in employees:
        if employee["name"] == search_name:
            found = True
            break
    if found:
        print("Employee Found")
        print("Name: ", employee["name"])
        print("Salary: ", employee["salary"])
    else:
        print("Employee not found: ")

employees = [
    {"name" : "Ali", "salary" : 30000},
    {"name" : "Ahmad", "salary" : 45000},
    {"name" : "Hamad", "salary" : 25000},
    {"name" : "Ramzan", "salary" : 60000},
    {"name" : "Usman", "salary" : 40000 },
]
search_employee(employees)
