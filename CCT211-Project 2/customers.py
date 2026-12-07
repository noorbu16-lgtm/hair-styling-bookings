class Customer:
    def __init__(self, id, name, email, number):
        self.id = id
        self.name = name
        self.email = email
        self.number = number
        # checks if the customer is a returning customer
        self.again = False

    def has_returned(self):
        # if the customer is a retrning customer
        self.again = True

    def update_email(self, new_email):
        # changing email
        self.email = new_email

    def update_number(self, new_number):
        # changing number
        self.number = new_number
