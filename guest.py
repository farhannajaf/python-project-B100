
class Guest:
    """Stores and manages hotel guest information."""

    def __init__(self, guest_id, name, email, phone_number):
        self.guest_id = guest_id
        self.name = name
        self.email = email
        self.phone_number = phone_number

    # Getters
    def get_name(self):
        return self.name

    def get_email(self):
        return self.email

    def get_phone_number(self):
        return self.phone_number

    # Setters
    def set_name(self, new_name):
        if new_name.strip():
            self.name = new_name
        else:
            print("Name cannot be empty.")

    def set_email(self, new_email):
        if "@" in new_email and "." in new_email:
            self.email = new_email
        else:
            print("Please enter a valid email address.")

    def set_phone_number(self, new_phone_number):
        if new_phone_number.strip():
            self.phone_number = new_phone_number
        else:
            print("Phone number cannot be empty.")

    def display_details(self):
        """Display the guest's information."""
        print("Guest ID:", self.guest_id)
        print("Name:", self.name)
        print("Email:", self.email)
        print("Phone Number:", self.phone_number)

    def update_details(self, name, email, phone_number):
        self.set_name(name)
        self.set_email(email)
        self.set_phone_number(phone_number)
        print("Guest details updated successfully.")

    def delete_guest(self):
        print("Guest", self.name, "has been deleted.")

    def register_guest(self):
        print("Guest", self.name, "registered successfully.")


