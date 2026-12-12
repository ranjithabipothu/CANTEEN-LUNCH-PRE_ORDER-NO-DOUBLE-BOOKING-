from datetime import datetime
import booking
 
 
def read_date():
    text = input("Date (DD-MM-YYYY): ").strip()
    return datetime.strptime(text, "%d-%m-%Y").strftime("%Y-%m-%d")
 
 
def main():
    booking.create_table()
    while True:
        print("\n1. Show free slots  2. Book a slot  3. My bookings  4. Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "1":
                print("Free slots:", ", ".join(booking.free_slots(read_date())) or "none")
            elif choice == "2":
                name = input("Your name: ").strip()
                day = read_date()
                slot = input("Slot time: ").strip()
                if slot not in booking.SLOT_TIMES:
                    print("Invalid slot time.")
                elif booking.book_slot(name, day, slot):
                    print("Booked.")
                else:
                    print("Sorry, that slot is already booked.")
            elif choice == "3":
                for row in booking.my_bookings(input("Your name: ").strip()):
                    print(row)
            elif choice == "4":
                break
            else:
                print("Invalid choice.")
        except ValueError:
            print("Wrong date format. Use DD-MM-YYYY.")
 
 
main()

