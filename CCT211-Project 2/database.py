import csv
from customers import Customer

class Database:
    def __init__(self):
        self.customer_file = "customers.csv"

    def load_customers(self):
        customers = []

        with open(self.customer_file, "r", newline="") as file:
            reader = csv.DictReader(file)
            # go through each customer
            for row in reader:
                # create customer object
                customer = Customer(
                    row["id"],
                    row["name"],
                    row["email"],
                    row["number"]
                )

                # add customer object to list
                customers.append(customer)

            return customers

    # add customers
    def add_customer(self, customer):


        with open(self.customer_file, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                customer.id,
                customer.name,
                customer.email,
                customer.number])
           




