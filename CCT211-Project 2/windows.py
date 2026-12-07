from tkinter import Frame, Button, Entry, Label, messagebox
from tkinter import ttk
from database import Database

# window to display customer info


class Customer_Window(Frame):
    def __init__(self, window):
        super().__init__(window)

        self.database = Database()
        # create a Treeview widget
        # https://www.pythontutorial.net/tkinter/tkinter-treeview/
        # show= "headings" creates a Treeview widget without the tree
        # column #0
        self.customers_table = ttk.Treeview(self,
                                            columns=[
                                                "ID", "Name", "Email", "Phone"],
                                             show="headings")
        # coloumn headings
        # https://www.pythontutorial.net/tkinter/tkinter-treeview/
        # .column was used to help define column widths
        # to make sure they all fit on the frame properly
        self.customers_table.heading("ID", text="ID")
        self.customers_table.column("ID", width=40)

        self.customers_table.heading("Name", text="Name")
        self.customers_table.column("Name", width=40)

        self.customers_table.heading("Email", text="Email")
        self.customers_table.column("Email", width=40)

        self.customers_table.heading("Phone", text="Phone")
        self.customers_table.column("Phone", width=40)

        self.customers_table.pack(fill="both", expand=True)

        # display customers
        self.display_customers()

        # label for customer id
        self.id_label = Label(self, text="Enter Customer ID:")
        self.id_label.pack()

        # entry for customer id
        self.id_entry = Entry(self)
        self.id_entry.pack()

        # delete customer buttom
        self.delete_button = Button(
            self,
            text="Delete Customer",
            command=self.customer_delete
        )
        self.delete_button.pack()

    # to delete a customer from the treeview and csv file
    def customer_delete(self):

        # get customer id entered by user
        customer_id = self.id_entry.get()

        # delete that customer from the database
        self.database.delete_customer(customer_id)

        # refresh customers
        self.display_customers()

    # display all the customers registered
    def display_customers(self):

        # delete existing rows
        for row in self.customers_table.get_children():
            self.customers_table.delete(row)

        # get all the customers from the file
        customers = self.database.load_customers()

        for customer in customers:
            # insert customer info into the treeview
            self.customers_table.insert(
                "",
                "end",
                values=(
                    customer.id,
                    customer.name,
                    customer.email,
                    customer.number
                )
            )

    # add a new customer at the end of the treeview
    def display_new_customer(self, customer):
        # when logging in a new appointment,
        # add the new customer at the end of the treeview
        self.customers_table.insert(
            "",
            "end",
            values=(
                customer.id,
                customer.name,
                customer.email,
                customer.number
            )
        )


class Appointment_Window(Frame):
    def __init__(self, window, appointments):
        super().__init__(window)

        self.database = Database()
        # a list of Appointment objects
        self.appointments = appointments

        # label for total number of appointments scheduled
        self.total_appointments_label = Label(self,
                                            text=f"Total number of appointments: {self.get_total_appointments()}")
        # Treeview
        # https://www.pythontutorial.net/tkinter/tkinter-treeview/
        # show= "headings" creates a Treeview widget without the tree
        # column #0
        self.appointments_table = ttk.Treeview(
            self,
            columns=["Date", "Time", "Customer", "Service", "Stylist"],
            show="headings"
            )
        # coloumn headings
        # https://www.pythontutorial.net/tkinter/tkinter-treeview/
        # .column was used to help define column widths
        # to make sure they all fit on the frame properly
        self.appointments_table.heading("Date", text="Date")
        self.appointments_table.column("Date", width=40)

        self.appointments_table.heading("Time", text="Time")
        self.appointments_table.column("Time", width=40)

        self.appointments_table.heading("Customer", text="Customer")
        self.appointments_table.column("Customer", width=40)

        self.appointments_table.heading("Service", text="Service")
        self.appointments_table.column("Service", width=40)

        self.appointments_table.heading("Stylist", text="Stylist")
        self.appointments_table.column("Stylist", width=40)

        self.appointments_table.pack(fill="both", expand=True)

        # label for number of appointments
        self.total_appointments_label.pack()

        # label for customer name
        self.id_label = Label(self, text="Enter Customer name:")
        self.id_label.pack()

        # entry for customer name
        self.id_entry = Entry(self)
        self.id_entry.pack()

        # label for date
        self.appointment_label = Label(
            self, text="Enter Appointment date in the following format:")
        self.appointment_label2 = Label(self, text="January 1 2000")

        self.appointment_label.pack()
        self.appointment_label2.pack()

        # entry for customer name
        self.appointment_entry = Entry(self)
        self.appointment_entry.pack()

        # delete appointment button
        self.delete_button = Button(
            self,
            text="Delete Appointment",
            command=self.appointment_delete
        )
        self.delete_button.pack()

        # display appointments
        self.display_appointments()

    # to delete an appointment
    def appointment_delete(self):

        # get customer's name entered by user
        # and get the date of the appointment
        name = self.id_entry.get()
        date = self.appointment_entry.get()

        # delete that appointment from the tree and database
        self.delete_appointment(name, date)

        # refresh customers
        self.display_appointments()

    def display_appointments(self):

        # update total number of appointments
        self.total_appointments_label.config(text=f"Total number of appointments: {self.get_total_appointments()}")

        # so the tree wont duplicate rows
        self.clear_appointments()

        # loop through all appointment objects
        for appoint in self.appointments:
            # insert customer info into the treeview
            self.appointments_table.insert(
                "",
                "end",
                values=(
                    appoint.date,
                    appoint.time,
                    appoint.customer.name,
                    appoint.service,
                    appoint.stylist
                )
            )

    def display_new_appointment(self, appointment):

        # when logging in a new appointment,
        # add the new customer at the end of the treeview
        # update total appointments label
        self.total_appointments_label.config(text=f"Total number of appointments: {self.get_total_appointments()}")
        self.appointments_table.insert(
            "",
            "end",
            values=(
                appointment.date,
                appointment.time,
                appointment.customer.name,
                appointment.service,
                appointment.stylist
            )
        )

    def delete_appointment(self, name, date):
        # check each appointment
        # find the appointment we want to delete
        # update number of appointments
        self.total_appointments_label.config(text=f"Total number of appointments: {self.get_total_appointments()}")

        # create a copy of self.appointments in case of aliasing
        new_appointments = self.appointments.copy()
        # contans all the appointments that aren't the one we want to delete
        existing_appointments = []

        # add all the appointments that aren't the deleted one in
        # existing_appointments
        for appoint in new_appointments:
            # if it's not the appointment, add it
            if not (
                name == appoint.customer.name
                and date.split() == appoint.date
            ):
                existing_appointments.append(appoint)

        # create a new dictionary without the deleted appointment
        # https://www.geeksforgeeks.org/python/python-list-clear-meth
        self.appointments.clear()
        self.appointments = self.appointments + existing_appointments

    def clear_appointments(self):
        # removes all appointments on the table
        # this is so we can display a table with new information
        # when deleting an appointment
        for appoint in self.appointments_table.get_children():
            self.appointments_table.delete(appoint)

    def get_total_appointments(self):
        # get the total number of appointments scheduled
        return len(self.appointments)
