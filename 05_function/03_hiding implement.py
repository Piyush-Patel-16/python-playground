def get_input():
    
    Name = input("Enter Name :")
    RollNo = input("Enter roll :")
    
    print(f"Name is {Name} and rollno is {RollNo}")
    
def validate():
    
    print("Validating the user info")


def save_to_db():
    print("saving to database")
    
def register_user():
    
    get_input()
    validate()
    save_to_db()
    print("The user is regsitered")
    
register_user()
