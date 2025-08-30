employees_projects = {
    "John": ["Alpha", "Beta"],
    "Jane": ["Beta", "Gamma"],
    "Doe": ["Alpha", "Delta"]
}

all_projects ={unique_project 
               for i in employees_projects.values() 
               for unique_project in i}

employees_in_beta = {employee 
                     for employee,project in employees_projects.items() 
                     if "Beta" in project}

print(all_projects)
print(employees_in_beta)
