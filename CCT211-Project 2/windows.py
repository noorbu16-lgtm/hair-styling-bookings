from tkinter import Frame, Button, Entry, Label, messagebox
from tkinter import ttk
from database import Database

# window to display customer info
class Customer_Window(Frame):
    def __init__(self, window):
        super().__init__(window)

        self.database = Database()
        # Treeview
        self.customers_table = ttk.Treeview(self,
                                  columns=["ID", "Name", "Email", "Phone"] 
                                  )
        # coloumn headings
        self.customers_table.heading("ID", text="ID")
        self.customers_table.heading("Name", text="Name")
        self.customers_table.heading("Email", text="Email")
        self.customers_table.heading("Phone", text="Phone")
 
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

    def customer_delete(self):

        # get customer id entered by user
        customer_id = self.id_entry.get()
        
        # delete that customer from the database
        self.database.delete_customer(customer_id)

        # refresh customers
        self.display_customers()

    def display_customers(self):

        # delete existing rows
        for row in self.customers_table.get_children():
            self.customers_table.delete(row)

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
        self.appointments = appointments
        # Treeview
        # show = "headings" hides the first empty column
        self.appointments_table = ttk.Treeview(self,
                                  columns=["Date", "Time", "Customer", "Service", "Stylist"] 
                                  , show="headings")
        # coloumn headings
        self.appointments_table.heading("Date", text="Date")
        self.appointments_table.heading("Time", text="Time")
        self.appointments_table.heading("Customer", text="Customer")
        self.appointments_table.heading("Service", text="Service")
        self.appointments_table.heading("Stylist", text="Stylist")
 
        self.appointments_table.pack(fill="both", expand=True)

        # display appointments
        self.display_appointments()


    def display_appointments(self):
    # {'name': appointment object}
    # appointment object has self.date, self.time, self.customer
    # customer is a seperate object

        for appointment in self.appointments:
            appointment_object = self.appointments[appointment]
            # insert customer info into the treeview
            self.appointments_table.insert(
                "",
                "end",
                values= (
                    appointment_object.date,
                    appointment_object.time, 
                    appointment,
                    appointment_object.service,
                    appointment_object.stylist
                )
        )
            
    def display_new_appointment(self, appointment):

        # when logging in a new appointment,
        # add the new customer at the end of the treeview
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

