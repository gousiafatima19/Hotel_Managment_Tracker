
from room import add_room, book_room, view_all_bookings, view_available_rooms, view_room_history
from guest import register_guest, view_all_bookings , check_out_guest
from billing import calculate_bill

def main():
    while True:
        print("\n" + "="*50)
        print("           HOTELIO MANAGEMENT SYSTEM")
        print("="*50)
        print("""
        1. Add Room
        2. View Available Rooms
        3. Register Guest
        4. Book Room
        5. Check-Out Guest
        6. Generate Bill
        7. View All Current Bookings
        8. Search Guest by Name
        9. View Room History
        10. Exit
        """)
        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_room()
        elif choice == 2:
            view_available_rooms()
        elif choice == 3:
            register_guest() 
        elif choice == 4:
            book_room()
        elif choice == 5:
            check_out_guest()
        elif choice == 6:
            calculate_bill()
        elif choice == 7:
            view_all_bookings()
        elif choice == 8:
            pass
        elif choice == 9:
            view_room_history()
        elif choice == 10:
            print("Exiting the system. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")  
if __name__ == "__main__":
    main()
  