
from datetime import datetime


class Reservation:
    """Stores and manages hotel reservation information."""

    def __init__(self, reservation_id, guest_id, room_number,
                 check_in_date, check_out_date):
        self.reservation_id = reservation_id
        self.guest_id = guest_id
        self.room_number = room_number
        self.check_in_date = check_in_date
        self.check_out_date = check_out_date
        self.reservation_status = "Confirmed"

    # Getter
    def get_reservation_status(self):
        return self.reservation_status

    # Setter
    def set_reservation_status(self, new_status):
        if new_status in ["Confirmed", "Cancelled"]:
            self.reservation_status = new_status
        else:
            print("Invalid reservation status.")

    def create_reservation(self):
        self.set_reservation_status("Confirmed")
        print("Reservation created successfully.")

    def cancel_reservation(self):
        if self.reservation_status == "Cancelled":
            print("This reservation is already cancelled.")
        else:
            self.set_reservation_status("Cancelled")
            print("Reservation cancelled successfully.")

    def calculate_cost(self, price_per_night):
        """Calculate the total cost based on the number of nights."""
        try:
            check_in = datetime.strptime(
                self.check_in_date, "%Y-%m-%d"
            )
            check_out = datetime.strptime(
                self.check_out_date, "%Y-%m-%d"
            )
        except ValueError:
            print("Invalid date format. Use YYYY-MM-DD.")
            return 0

        number_of_nights = (check_out - check_in).days

        if number_of_nights <= 0:
            print("Check-out must be after check-in.")
            return 0

        if price_per_night <= 0:
            print("Room price must be greater than zero.")
            return 0

        return number_of_nights * price_per_night

    def display_reservation(self):
        """Display all details of the reservation."""
        print("Reservation ID:", self.reservation_id)
        print("Guest ID:", self.guest_id)
        print("Room Number:", self.room_number)
        print("Check-in:", self.check_in_date)
        print("Check-out:", self.check_out_date)
        print("Status:", self.get_reservation_status())

