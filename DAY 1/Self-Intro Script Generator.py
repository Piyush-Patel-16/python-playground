import datetime
# datetime module import kiya gaya hai
# jisse hum current date nikal sakte hain

# User se naam input lena
name = input("What is your name?: ").strip()
# .strip() extra spaces remove karta hai

# User se age input lena
age = input("How old are you?: ").strip()

# User se favourite hobby lena
hobby = input("What is your favorite hobby?: ").strip()

# User se profession (job) lena
profession = input("What is your profession?: ").strip()

# User se city lena
city = input("Which city do you live in?: ").strip()

# Intro message banana using f-strings
# f-string ki help se variables directly string ke andar aa jaate hain
intro_message = (
    f"Hello, my name is {name}. I am {age} years old and live in {city}.\n"
    f"I work as a {profession} and I enjoy {hobby} in my free time.\n"
    f"Nice to meet you!"
)

# Aaj ki current date nikalna
current_date = datetime.date.today().isoformat()
# isoformat() date ko YYYY-MM-DD format mein convert karta hai

# Intro message ke end mein date add karna
intro_message += f"\nLogged on: {current_date}"

# Border banana (80 stars ka)
border = "*" * 80

# Final output create karna
# Upar aur neeche border hoga aur beech mein message
final_output = f"{border}\n{intro_message}\n{border}"

# Final output print karna
print("\n" + final_output)
