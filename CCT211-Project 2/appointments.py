class Appointment:
    def __init__(self, date, time, customer, service, stylist):

        self.date = date  # ["month", "date", "year"]
        self.time = time
        self.customer = customer  # a Customer object
        self.service = service
        self.stylist = stylist

    def change_date(self, new_date):
        # change the appointment date
        self.date = new_date

    def change_time(self, new_time):
        # change the appointment time
        self.time = new_time


