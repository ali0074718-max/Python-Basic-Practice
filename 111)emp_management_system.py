employees = [
    {"name" : "Ali", "salary" : 30000},
    {"name" : "Ahmad", "salary" : 45000},
    {"name" : "Hamad", "salary" : 25000},
    {"name" : "Ramzan", "salary" : 60000},
    {"name" : "Usman", "salary" : 40000}

]
def show_employees(employees):
    for employee in employees:
        print("Name: ", employee["name"])
        print("Salary: ", employee["salary"])
        print("--------------------")

employees = [
        {"name" : "Ali", "salary" : 30000},
        {"name" : "Ahmad", "salary" : 45000},
        {"name" : "Hamad", "salary" : 25000},
        {"name" : "Ramzan", "salary" : 60000},
        {"name" : "Usman", "salary" : 40000}
]
show_employees(employees)
