
class Customer:
    def __init__(self, name, email, number):

        self.name = name
        self.email = email
        self.number = number
        # whether or not the customer has been hee twice
        self.again = False

    def has_returned(self):
        self.again = True