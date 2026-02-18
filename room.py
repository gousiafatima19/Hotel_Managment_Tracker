room = [{
    "room_number":101,
    "room_type":"single",
    "price":100,
    "availability":True
},
{
    "room_number":102,
    "room_type":"double",
    "price":200,
    "availability":True
},{
    "room_number":103,
    "room_type":"suite",
    "price":300,
    "availability":True
},{
    "room_number":104,
    "room_type":"single",
    "price":100,
    "availability":True
},{
    "room_number":105,
    "room_type":"double",
    "price":200,
    "availability":True
},]

def add_room():
    room_number = int(input("Enter room number: "))
    room_type = input("Enter room type (single/double/suite): ")
    price = float(input("Enter room price: "))
    availability = True

    new_room = {
        "room_number": room_number,
        "room_type": room_type,
        "price": price,
        "availability": availability
    }
    room.append(new_room)
    print(f"Room {room_number} added successfully!")

def view_available_rooms():
    print("\nAvailable Rooms:")
    for r in room:
        if r["availability"]:
            print(f"Room {r['room_number']} - {r['room_type']} - ${r['price']}")

def book_room():
    room_number =int(input("Enter room number to book: "))
    for r in room:
        if r["room_number"] == room_number:
            if r["availability"]:
                r["availability"] = False
                print(f"Room {room_number} booked successfully!")
            else:
                print(f"Room {room_number} is already booked.")
            return
    print(f"Room {room_number} not found.")

def view_all_bookings():
    print("\nCurrent Bookings:")
    for r in room:
        if not r["availability"]:
            print(f"Room {r['room_number']} - {r['room_type']} - ${r['price']}")
            
def view_room_history():
    print("\nRoom History:")
    for r in room:
        status = "Available" if r["availability"] else "Booked"
        print(f"Room {r['room_number']} - {r['room_type']} - ${r['price']} - {status}")
