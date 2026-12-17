
import csv
import os


class Storage:
    """Handles saving and loading hotel information using CSV files."""

    def __init__(self):
        folder = os.path.dirname(os.path.abspath(__file__))

        self.guests_file = os.path.join(folder, "guests.csv")
        self.rooms_file = os.path.join(folder, "rooms.csv")
        self.reservations_file = os.path.join(
            folder, "reservations.csv"
        )

    def save_guests(self, guests):
        with open(self.guests_file, "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "guest_id", "name", "email", "phone_number"
            ])

            for guest in guests:
                writer.writerow([
                    guest.guest_id,
                    guest.get_name(),
                    guest.get_email(),
                    guest.get_phone_number()
                ])

        print("Guest information saved successfully.")

    def save_rooms(self, rooms):
        with open(self.rooms_file, "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "room_number", "room_type",
                "price_per_night", "availability"
            ])

            for room in rooms:
                writer.writerow([
                    room.room_number,
                    room.room_type,
                    room.get_price(),
                    room.get_availability()
                ])

        print("Room information saved successfully.")

    def save_reservations(self, reservations):
        with open(self.reservations_file, "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "reservation_id", "guest_id", "room_number",
                "check_in_date", "check_out_date", "status"
            ])

            for reservation in reservations:
                writer.writerow([
                    reservation.reservation_id,
                    reservation.guest_id,
                    reservation.room_number,
                    reservation.check_in_date,
                    reservation.check_out_date,
                    reservation.get_reservation_status()
                ])

        print("Reservation information saved successfully.")

    def load_guests(self):
        from guest import Guest

        guests = []

        if os.path.exists(self.guests_file):
            with open(self.guests_file, "r", newline="") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    guest = Guest(
                        int(row["guest_id"]),
                        row["name"],
                        row["email"],
                        row["phone_number"]
                    )
                    guests.append(guest)

        return guests

    def load_rooms(self):
        from room import Room

        rooms = []

        if os.path.exists(self.rooms_file):
            with open(self.rooms_file, "r", newline="") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    room = Room(
                        int(row["room_number"]),
                        row["room_type"],
                        float(row["price_per_night"]),
                        row["availability"] == "True"
                    )
                    rooms.append(room)

        return rooms

    def load_reservations(self):
        from reservation import Reservation

        reservations = []

        if os.path.exists(self.reservations_file):
            with open(self.reservations_file, "r", newline="") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    reservation = Reservation(
                        int(row["reservation_id"]),
                        int(row["guest_id"]),
                        int(row["room_number"]),
                        row["check_in_date"],
                        row["check_out_date"]
                    )

                    reservation.set_reservation_status(row["status"])
                    reservations.append(reservation)

        return reservations

