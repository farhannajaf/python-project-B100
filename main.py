
from guest import Guest
from room import Room
from reservation import Reservation
from hotel import Hotel
from storage import Storage
from datetime import datetime


hotel = Hotel("Grand Hotel")
storage = Storage()

# Load previously saved information
hotel.guests = storage.load_guests()
hotel.rooms = storage.load_rooms()
hotel.reservations = storage.load_reservations()


def main_menu():
    while True:
        print("\n===== HOTEL MANAGEMENT SYSTEM =====")
        print("1. Register Guest")
        print("2. View All Guests")
        print("3. Add Room")
        print("4. View All Rooms")
        print("5. Make Reservation")
        print("6. View All Reservations")
        print("7. Cancel Reservation")
        print("8. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                guest_id = int(input("Enter Guest ID: "))

                if hotel.find_guest(guest_id) is not None:
                    print("Guest ID already exists.")
                    continue

                name = input("Enter Guest Name: ")
                email = input("Enter Guest Email: ")
                phone = input("Enter Phone Number: ")

                guest = Guest(guest_id, name, email, phone)
                hotel.add_guest(guest)
                storage.save_guests(hotel.guests)

            elif choice == "2":
                if not hotel.guests:
                    print("No guests found.")
                else:
                    for guest in hotel.guests:
                        guest.display_details()

            elif choice == "3":
                room_number = int(input("Enter Room Number: "))

                if any(room.room_number == room_number
                       for room in hotel.rooms):
                    print("Room number already exists.")
                    continue

                room_type = input("Enter Room Type: ")
                price = float(input("Enter Price Per Night: "))

                if price <= 0:
                    print("Price must be greater than zero.")
                    continue

                room = Room(room_number, room_type, price)
                hotel.add_room(room)
                storage.save_rooms(hotel.rooms)

            elif choice == "4":
                if not hotel.rooms:
                    print("No rooms found.")
                else:
                    for room in hotel.rooms:
                        room.display_room()

            elif choice == "5":
                reservation_id = int(input("Enter Reservation ID: "))

                if any(reservation.reservation_id == reservation_id
                       for reservation in hotel.reservations):
                    print("Reservation ID already exists.")
                    continue

                guest_id = int(input("Enter Guest ID: "))
                room_number = int(input("Enter Room Number: "))
                check_in = input("Enter Check-in Date (YYYY-MM-DD): ")
                check_out = input("Enter Check-out Date (YYYY-MM-DD): ")

                # Convert the entered dates into date objects
                check_in_date = datetime.strptime(
                    check_in, "%Y-%m-%d"
                )
                check_out_date = datetime.strptime(
                    check_out, "%Y-%m-%d"
                )

                # Check that the dates are valid
                if check_out_date <= check_in_date:
                    print("Check-out date must be after check-in date.")
                    continue

                guest = hotel.find_guest(guest_id)

                available_room = None

                for room in hotel.rooms:
                    if room.room_number == room_number:
                        available_room = room
                        break

                if guest is None:
                    print("Guest not found.")

                elif available_room is None:
                    print("Room not found.")

                else:
                    # Check for overlapping confirmed reservations
                    conflict = False

                    for reservation in hotel.reservations:
                        if (reservation.room_number == room_number
                                and reservation.get_reservation_status()
                                == "Confirmed"):

                            existing_check_in = datetime.strptime(
                                reservation.check_in_date, "%Y-%m-%d"
                            )

                            existing_check_out = datetime.strptime(
                                reservation.check_out_date, "%Y-%m-%d"
                            )

                            if (check_in_date < existing_check_out
                                    and check_out_date > existing_check_in):
                                conflict = True
                                break

                    if conflict:
                        print(
                            "Room is already reserved for these dates."
                        )

                    else:
                        reservation = Reservation(
                            reservation_id,
                            guest_id,
                            room_number,
                            check_in,
                            check_out
                        )

                        cost = reservation.calculate_cost(
                            available_room.price_per_night
                        )

                        if cost > 0:
                            hotel.add_reservation(reservation)

                            storage.save_reservations(
                                hotel.reservations
                            )

                            print("Total Room Cost:", cost)

            elif choice == "6":
                hotel.display_all_reservations()

            elif choice == "7":
                reservation_id = int(
                    input("Enter Reservation ID to cancel: ")
                )

                found_reservation = None

                for reservation in hotel.reservations:
                    if reservation.reservation_id == reservation_id:
                        found_reservation = reservation
                        break

                if found_reservation is None:
                    print("Reservation not found.")

                elif found_reservation.get_reservation_status() == "Cancelled":
                    print("This reservation is already cancelled.")

                else:
                    found_reservation.cancel_reservation()

                    storage.save_reservations(
                        hotel.reservations
                    )

                    print("Reservation cancelled successfully.")

            elif choice == "8":
                print("Thank you for using the Hotel Management System!")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError:
            print("Invalid input. Please enter the correct information.")


main_menu()
