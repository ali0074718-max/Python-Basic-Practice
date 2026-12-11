def salary_report(salaries):
    list_salaries = []

    for employee in salaries:
        list_salaries.append(employee["salary"])

    print("Total Salaries: ", sum(list_salaries))
    print("Highest Salary: ", max(list_salaries))
    print("Lowest Salary: ", min(list_salaries))
    print("Average Salary: ", sum(list_salaries)/len(list_salaries))

employees = [
    {"name" : "Ali", "salary" : 30000},
    {"name" : "Ahmad", "salary" : 45000},
    {"name" : "Hamad", "salary" : 25000},
    {"name" : "Ramzan", "salary" : 60000},
    {"name" : "Usman", "salary" : 40000},
]
salary_report(employees)


