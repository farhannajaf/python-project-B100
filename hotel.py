
class Hotel:
    """Manages guests, rooms, and reservations in the hotel."""

    def __init__(self, hotel_name):
        self.hotel_name = hotel_name
        self.guests = []
        self.rooms = []
        self.reservations = []

    def add_guest(self, guest):
        """Add a guest if their ID does not already exist."""
        if self.find_guest(guest.guest_id) is not None:
            print("Guest ID already exists.")
            return False

        self.guests.append(guest)
        print("Guest added successfully.")
        return True

    def add_room(self, room):
        """Add a room if its number does not already exist."""
        if self.find_room(room.room_number) is not None:
            print("Room number already exists.")
            return False

        if room.price_per_night <= 0:
            print("Room price must be greater than zero.")
            return False

        self.rooms.append(room)
        print("Room added successfully.")
        return True

    def find_guest(self, guest_id):
        """Find a guest using their guest ID."""
        for guest in self.guests:
            if guest.guest_id == guest_id:
                return guest
        return None

    def find_room(self, room_number):
        """Find a room using its room number."""
        for room in self.rooms:
            if room.room_number == room_number:
                return room
        return None

    def find_reservation(self, reservation_id):
        """Find a reservation using its reservation ID."""
        for reservation in self.reservations:
            if reservation.reservation_id == reservation_id:
                return reservation
        return None

    def add_reservation(self, reservation):
        """Add a reservation if its ID is unique."""
        if self.find_reservation(reservation.reservation_id) is not None:
            print("Reservation ID already exists.")
            return False

        self.reservations.append(reservation)
        print("Reservation added successfully.")
        return True

    def display_all_reservations(self):
        """Display all hotel reservations."""
        if not self.reservations:
            print("No reservations found.")
        else:
            for reservation in self.reservations:
                reservation.display_reservation()
