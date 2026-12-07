age = int(input("Enter Your Age : "))

license = input("Do you have license ?").lower()

if age >= 18:

    if license == 'yes':
        print("You can drive")
    else:
        print("Please get your license")
else:
    print("You are minor")