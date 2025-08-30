seat_type = input("Enter the seat type( Sleeper/ A/C / General / Luxury ):").lower()

match seat_type:
    case "sleeper":
        print("Sleeper --> Just like general coach with beds and no A/C but reservation is required")
    case "a/c":
        print("A/C--> Just like sleeper but with A/C and more cleanliness in coach and clean toilets")
    case "general":
        print("General--> A chair coach no reservation is required before hand ")
    case "luxury":
        print("Luxury--> Just like A/C with personal cabin and other facilites are provided on the way")
    case _ :
        print("Invaild seat type")