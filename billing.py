import guest
def calculate_bill():
    name = input("Enter guest name to calculate bill: ")
    for g in guest.guest:
        if g["name"].lower() == name.lower():
            check_in_date = g["check_in_date"]
            check_out_date = g["check_out_date"]
            room_number = g["boooked_room"]
            # Assuming a fixed rate per night for simplicity
            rate_per_night = 100  
            # Calculate the number of nights stayed
            from datetime import datetime
            check_in = datetime.strptime(check_in_date, "%Y-%m-%d")
            check_out = datetime.strptime(check_out_date, "%Y-%m-%d")
            nights_stayed = (check_out - check_in).days
            total_bill = nights_stayed * rate_per_night
            print(f"Guest Name: {g['name']}, Room: {room_number}, Nights Stayed: {nights_stayed}, Total Bill: ${total_bill}")
            return
    print("Guest not found.")