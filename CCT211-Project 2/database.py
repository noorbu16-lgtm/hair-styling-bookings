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

    def customer_id(self):
        # gets the last row number
        id = 0
        with open(self.customer_file, "r", newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                id += 1

        return id

    # deleting customers
    def delete_customer(self, customer_id):

        customers = self.load_customers()

        with open(self.customer_file, "w", newline="") as file:

            writer = csv.DictWriter(
                file,
                fieldnames=["id", "name", "email", "number"]
                )
            writer.writeheader()
            # check each customer
            for customer in customers:
                # keep the customers that don't
                # have same id as the one we want to delete
                if customer.id != customer_id:

                    writer.writerow({
                        "id": customer.id,
                        "name": customer.name,
                        "email": customer.email,
                        "number": customer.number
                    })
