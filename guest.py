guest = [{
    "name": "John Doe",
    "age": 30,
    "gender": "Male",
    "contact": "123-456-7890",  
    "email": "john.doe@example.com",
    "boooked_room": "101",
    "check_in_date": "2024-01-01",
    "check_out_date": "2024-01-05"
    },
    {
    "name": "Jane Smith",
    "age": 25,
    "gender": "Female",
    "contact": "987-654-3210",  
    "email": "jane.smith@example.com",
    "boooked_room": "102",
    "check_in_date": "2024-01-01",
    "check_out_date": "2024-01-05"
    },
    {
    "name": "divan",
    "age": 30,
    "gender": "Male",
    "contact": "123-456-7890",  
    "email": "divan@example.com",
    "boooked_room": "103",
    "check_in_date": "2024-01-01",
    "check_out_date": "2024-01-05"
    }]
def register_guest():
    name = input("Enter guest name: ")
    age = int(input("Enter guest age: "))
    gender = input("Enter guest gender: ")
    contact = input("Enter guest contact number: ")
    email = input("Enter guest email: ")
    booked_room = input("Enter booked room number: ")
    check_in_date = input("Enter check-in date (YYYY-MM-DD): ")
    check_out_date = input("Enter check-out date (YYYY-MM-DD): ")
    new_guest = {
        "name": name,
        "age": age,
        "gender": gender,
        "contact": contact,
        "email": email,
        "boooked_room": booked_room,
        "check_in_date": check_in_date, 
        "check_out_date": check_out_date
    }
    guest.append(new_guest)
    print(f"Guest {name} registered successfully!")
def view_all_bookings():
    for g in guest:
        print(f"Guest Name: {g['name']}, Room: {g['boooked_room']}, Check-in: {g['check_in_date']}, Check-out: {g['check_out_date']}")
def search_guest_by_name():
    name = input("Enter guest name to search: ")
    for g in guest:
        if g["name"].lower() == name.lower():
            print(f"Guest Name: {g['name']}, Room: {g['boooked_room']}, Check-in: {g['check_in_date']}, Check-out: {g['check_out_date']}")
            return
    print(f"Guest {name} not found.")
def check_out_guest():
    name = input("Enter guest name to check-out: ")
    for g in guest:
        if g["name"].lower() == name.lower():
            guest.remove(g)
            print(f"Guest {name} checked out successfully!")
            return
    print(f"Guest {name} not found.")