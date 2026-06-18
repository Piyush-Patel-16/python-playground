def calculate_age_min(age_years):
    DAYS_IN_YEARS = 365.25
    HOURS_IN_DAYS = 24
    MINS_IN_HOUR = 60
    
    total_days = age_years*DAYS_IN_YEARS
    total_hours = age_years*DAYS_IN_YEARS*HOURS_IN_DAYS
    total_mins = age_years*DAYS_IN_YEARS*HOURS_IN_DAYS*MINS_IN_HOUR
    
    return f"\nYour are approx\n-Total days old: {total_days:,}. \n-Total hours old: {total_hours:,}. \n-Total minutes old: {total_mins:,}."
    
while True:
    try:
        age_in_years = float(input("Enter the age:"))
        print(calculate_age_min(age_in_years))
        print()

        again = input("Would you like to try again (y/ press any key to exit):").lower()
        if again != "y":
            print("Good Bye!!")
            break
        
    except:
        print("Enter a valid value")

    