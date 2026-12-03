workshops = ("Game Design", "AI Chatbots", "Robotics")

registrations = {
    "maya": "Game Design",
    "jordan": "AI Chatbots",
    "alex": "Robotics",
    "sam": "Game Design",
    "taylor": "AI Chatbots"
}

checked_in = set()
exit = False


while not exit: 
    print("========== HACKATHON CHECK-IN ==========")
    print("1. View Workshops")
    print("2. Look Up a Registration")
    print("3. Check In a Student")
    print("4. View Attendance Report")
    print("5. Remove One Check-In")
    print("6. Clear All Check-Ins")
    print("7. Register a New Student")
    print("8. Change a Student's Workshop")
    print("9. View Check-Ins for One Workshop")
    print("10. Exit")

    answer = int(input("Enter:").strip())

# im a bit rusty since its been around a week, but to summarize the line below
# for i(game design) in the range of the index(number of location) of whatever is in workshops
#  print the index of i plus one (so the number doesnt start from zero when listing)
# and then print our i in workshops (aka game design ai chatbots or robotics.)
    if answer == 1:
        for i in range(len(workshops)):
            print(f"{i + 1}. {workshops[i]}")

    elif answer == 2:
        choice = input("Enter name of student:").strip().lower()
        if choice in registrations:
            print("Student:", choice)
            print("Workshop:", registrations[choice])
        else:
            print("Student not found")
#basically what i learned is .lower can make all the text lowercase, which makes it MUCH
#easier to use if statements or inputs when entering specific things like names, since
# before if a letter was uppercase it wouldnt detect it

    elif answer == 3:
        check_in = input("Student check in:").strip().lower()
        if check_in not in registrations:
            print("Student not found.")
        elif check_in in checked_in:
            print("This student is already checked in.")
        else:
            checked_in.add(check_in)
            print(check_in, " has been checked in.")

    elif answer == 4:
        #basically i think the line before uses set which we made at the beginning, 
        # and makes sure we use the keys specifically which are the names?
        registered_students = set(registrations.keys())
        still_waiting =  registered_students - checked_in

        print("========== ATTENDANCE REPORT ==========")
        print("Registered students:", len(registrations))
        print("Checked in:", len(checked_in))
        print("Still waiting for:", len(still_waiting))

        if len(still_waiting) == 0:
            print("Everyone is checked in!")
        else:
            for i in sorted(still_waiting):
                print("-", i)
#this fouth one was kind of hard, id like to practice something similar more,
#i dont feel very confident in keys and sets yet. everything else is very basic though
    elif answer == 5:
        if len(checked_in) == 0:
            print("There are no check-ins to remove.")
        else:
            remove = checked_in.pop()
            print("Removed check-in for", remove)
# i feel like we shouldve made it where we make it remove a specific name not random but ok
# i kinda get len() vs index() more
# len gives how many items in whatever, index gives the position
    elif answer == 6:
        six = True
        while six:
            confirm = input("Clear all check-ins? (yes/no): ").strip().lower()
            if confirm == "yes":
                checked_in.clear()
                print("All check-ins have been cleared.")
                six = False
            elif confirm == "no":
                print("Reset canceled.")
                six = False
            else:
                print("Please enter yes or no.")

    elif answer == 7:
        seven = True
        while seven:
            new_name = input("Enter student name:").strip().lower()
            if new_name != "":
                seven = False
            else:
                print("Name cannot be empty. Try again.")
#this checks above that the name is NOT an empty space
        if new_name in registrations:
            print("This student is already registered.")
#checks if already registered
        else:
            for i in range(len(workshops)):
                print(f"{i + 1}. {workshops[i]}")
            seven_workshop = True
# for loop in range of workshops
            while seven_workshop:
                number = int(input("Enter workshop number: ").strip())
                if number == 1:
                    new_workshop = workshops[0]
                    seven_workshop = False
                elif number == 2:
                    new_workshop = workshops[1]
                    seven_workshop = False
                elif number == 3:
                    new_workshop = workshops[2]
                    seven_workshop = False
                else:
                    print("Invalid choice. Try again.")
#once we have our name, we pick a workshop and it adds it to new workshop, then 
# makes seven_workshop false to shut up the loop
            registrations[new_name] = new_workshop
#this adds the name to dictionaru
            print(f"{new_name} is registered for {new_workshop}.")

    elif answer == 8:
        eight = True
        while eight:
            change_workshop = input("Enter student name:").strip().lower()
            if change_workshop != "":
                eight = False
            else:
                print("Name cannot be empty. Try again.")
#checks name isnt empty

        if change_workshop not in registrations:
            print("Student not found.")
        else:
            print("Current workshop:", registrations[change_workshop])
            for i in range(len(workshops)):
                print(f"{i + 1}. {workshops[i]}")
            eight_workshop = True
            while eight_workshop:
                number = input("Enter workshop number: ").strip()
                if number == "1":
                    registrations[change_workshop] = workshops[0]
                    eight_workshop = False
                elif number == "2":
                    registrations[change_workshop] = workshops[1]
                    eight_workshop = False
                elif number == "3":
                    registrations[change_workshop] = workshops[2]
                    eight_workshop = False
                else:
                    print("Invalid choice. Try again.")
    #lets us choose new workshop and updates it
            print(f"{change_workshop} is now in {registrations[change_workshop]}.")

    elif answer == 9:
        for i in range(len(workshops)):
            print(f"{i + 1}. {workshops[i]}")
        nine = True
        while nine:
            number = input("Enter workshop number: ").strip()
            if number == "1":
                chosen = workshops[0]
                nine = False
            elif number == "2":
                chosen = workshops[1]
                nine = False
            elif number == "3":
                chosen = workshops[2]
                nine = False
            else:
                print("Invalid choice. Try again.")
#just asks for which workshop u wanna check and then updates chosen to it
        in_workshop = set()
#still dont fully get set 
        for i in registrations:
            if registrations[i] == chosen:
                in_workshop.add(i)

        here = in_workshop & checked_in

        print(f"========== {chosen} CHECK-INS ==========")
        if len(here) == 0:
            print("Nobody has checked in for this workshop yet.")
        else:
            print("Checked in:", len(here))
            for i in sorted(here):
                print("-", i)

    elif answer == 10:
        print("Goodbye!")
        running = False
    else:
        print("Invalid choice. Please enter a number from 1 to 10.")