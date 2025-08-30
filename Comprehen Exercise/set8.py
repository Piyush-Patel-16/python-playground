classes_students = {
    "ClassA": ["Sam", "Alex", "Rita"],
    "ClassB": ["Rita", "Monica"],
    "ClassC": ["Alex", "Sam", "Jill"]
}

all_students = {students 
                for all_ in classes_students.values() 
                for students in all_}

classes_with_rita = {rita_ for rita_ , classes in classes_students.items() if "Rita" in classes}

print(all_students)
print(classes_with_rita)

