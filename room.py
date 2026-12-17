
class Room:
    """Stores information about a hotel room."""

    def __init__(self, room_number, room_type, price_per_night,
                 availability=True):
        self.room_number = room_number
        self.room_type = room_type
        self.price_per_night = price_per_night
        self.availability = availability

    # Getters
    def get_price(self):
        return self.price_per_night

    def get_availability(self):
        return self.availability

    # Setters
    def set_price(self, new_price):
        if new_price > 0:
            self.price_per_night = new_price
            print("Room price updated successfully.")
        else:
            print("Price must be greater than zero.")

    def set_availability(self, availability):
        self.availability = availability
        print("Room availability updated successfully.")

    def display_room(self):
        print("Room Number:", self.room_number)
        print("Room Type:", self.room_type)
        print("Price Per Night:", self.price_per_night)
        print("Available:", self.availability)

    def check_availability(self):
        return self.get_availability()

    def update_status(self, availability):
        self.set_availability(availability)

    def update_price(self, new_price):
        self.set_price(new_price)

