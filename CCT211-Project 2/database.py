import csv
from customers import Customer
import random


class Database:
    def __init__(self):
        self.customer_file = "customers.csv"
        # keep track of all customer ids so they can't
        # be repeated
        self.all_ids = []
        # keep track of # of customers to display
        self.total_customers = []

    def load_customers(self):
        # keep track of customers
        customers = []
        # reset ids to nothing so ids can't be duplicated
        self.all_ids = []

        # open the csv file
        with open(self.customer_file, "r", newline="") as file:
            reader = csv.DictReader(file)
            # go through each customer
            for row in reader:
                # create customer object
                self.all_ids.append(row["id"])
                customer = Customer(
                    row["id"],
                    row["name"],
                    row["email"],
                    row["number"]
                )

                # add customer object to lists
                customers.append(customer)
                self.total_customers.append(customer)

            return customers

    # add customers
    def add_customer(self, customer):

        # open the csv file
        with open(self.customer_file, "a", newline="") as file:
            writer = csv.writer(file)
            # add the customer to the csv file
            writer.writerow([
                customer.id,
                customer.name,
                customer.email,
                customer.number])

    def customer_id(self):
        # creates a random unique number as an id
        id = str(random.randint(1, 1000))

        # checks if that id already exists
        if id in self.all_ids:
            # if it does, create new ids until a
            # a unique one is created
            while id in self.all_ids:
                id = str(random.randint(1, 1000))

        # add the id to the ids list
        self.all_ids.append(id)

        return id

    # deleting customers
    def delete_customer(self, customer_id):

        customers = self.load_customers()

        # read the csv file
        with open(self.customer_file, "w", newline="") as file:

            writer = csv.DictWriter(
                file,
                fieldnames=["id", "name", "email", "number"]
                )
            writer.writeheader()
            # check each customer
            for customer in customers:
                # keep the customers that dont have same
                # id as the one we want to delete
                if customer.id != customer_id:

                    writer.writerow({
                        "id": customer.id,
                        "name": customer.name,
                        "email": customer.email,
                        "number": customer.number
                    })

    # shows how many customers are registered
    def get_total_num_customers(self):

        all_customers = 0

        # read the csv file
        with open(self.customer_file, "r", newline="") as file:
            reader = csv.DictReader(file)
            # go through each customer
            for row in reader:
                all_customers += 1

        return all_customers
