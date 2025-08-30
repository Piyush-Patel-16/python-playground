students_courses = {
    "Alice":["Maths","Physics","Chemistry"],
    "Bob":["Biology","Maths","English"],
    "Charlie":["Physics","History","Maths"]
}
unique_courses = {program
                 for course in students_courses.values()
                 for program in course}

student_in_maths = {x 
                    for x , courses in students_courses.items() 
                    if 'Maths' in courses}
                     

print(unique_courses)
print(student_in_maths)


