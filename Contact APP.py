# empty dictionary
contacts = {}
while True:
    print("\nWellcome Contact Book App")

    print("1.Create contact")
    print("2.View contact")
    print("3.Update contact")
    print("4.Delete contact")
    print("5.Serach contact")
    print("6.Count contact")
    print("7.Exit contact")

    choice = int(input("Enter your choice:"))
    if choice == 1:
        name = input("Enter your name:")
        if name in contacts:
            print(f"Contact name{name} already exists ")
        else:

            age = input("Enter age :")
            email = input("Enter email:")
            mobile = input("Enter mobile number:")
            contacts[name] = {"age": int(age), "email": email, "mobile": mobile}
            print(f"Contact {name} added succesfully")


    elif choice == 2:

        name = input("Enter your name to view:")
        if name in contacts:
            contact = contacts[name]
            print(f"Name: {name},Age:{age},Email:{email},Mobile number;{mobile}")
        else:
            print("Contact Not Found")

    elif choice == 3:
        name = input("Enter your name to Update:")
        if name in contacts:
            age = input("Enter your updated age :")
            email = input("Enter your updated email:")
            mobile = input("Enter your updated Mobile Number")
            contacts[name] = {"age": int(age), "email": email, "mobile": mobile}
        else:
            print("Contact Not Found ")

    elif choice == 4:
        name = input("Enter your name to Update:")
        if name in contacts:
            del contacts[name]
            print(f" contact name {name} has been deleted succesfully")

        else:
            print("Contact Not Found ")

    elif choice == 5:
        search_name = input("Enter your name to search:")
        found = False
        for name, contact in contacts.items():
            if search_name.lower() in name.lower():
                print(f"found-name{name},Age:{age},Mobile Number:{mobile},Email:{email}")
                found = True
                if not found:
                    print("No found your Contact:")

    elif choice == 6:
        print(f"Total Contact in your book :{len(contacts)}")


    elif choice == 7:
        print("Closing the App")
        break
    else:
        print("Invalid input ")