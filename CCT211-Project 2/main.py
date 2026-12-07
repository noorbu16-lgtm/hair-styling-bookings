from tkinter import ttk
from tkinter import Label, Frame, Button, Tk, Checkbutton, Entry, messagebox
from PIL import Image
from appointments import Appointment
from customers import Customer
from database import Database
from windows import Customer_Window
from windows import Appointment_Window

root = Tk()


class Window:
    def __init__(self, master):

        self.customer_database = Database()
        # to ensure that impossible appointments can't be made
        # keep track of appointments
        self.all_appointments = []

        # to check whether or not a customer has been here before
        self.returning_customer = False

        mainframe = Frame(master)
        mainframe.pack()

        master.title("Salon Name")
        # make the screen 640x480 big
        master.geometry("640x480")
        
        # create the home screen where the user will be able to
        # access the other frames
        self.frame1 = Frame(master, width=640, height=480, bg="white")
        # .pack_propagate(False) stops the frame from shrinking or
        # growing around the widgets and forces the frame to be
        # width=640 and height=480.
        # https://www.tutorialspoint.com/article/how-to-stop
        # -tkinter-frame-from-shrinking-to-fit-its-contents
        self.frame1.pack_propagate(False)
        self.frame1.place(x=0, y=0)

        # New Appointment
        self.frame2 = Frame(master, width=640, height=480, bg="white")
        self.frame2.pack_propagate(False)
        self.frame2.place(x=0, y=0)

        # Customer management
        self.frame3 = Frame(master, width=640, height=480, bg="white")
        self.frame3.pack_propagate(False)
        self.frame3.place(x=0, y=0)

        # customer screen
        self.customer_screen = Customer_Window(self.frame3)
        self.customer_screen.pack(fill="both", expand=True)

        # view apointments
        self.frame4 = Frame(master, width=640, height=480, bg="white")
        self.frame4.pack_propagate(False)
        self.frame4.place(x=0, y=0)
        
        # create the View Appointments frame
        self.view_appointment_screen = Appointment_Window(
            self.frame4, self.all_appointments)
        self.view_appointment_screen.pack(fill="both", expand=True)

        # label that displays "Welcome Back!" on the main frame
        self.label_staff_portal = Label(
            self.frame1,
            text="Staff Portal",
            width=45,
            font=(
                "Arial",
                20))
        self.label_staff_portal.pack(side="top")
        self.label_welcome = Label(
            self.frame1, text="Welcome Back!", font=(
                "Arial", 15))
        self.label_welcome.pack(side="top")
        
        # button that takes you to frame 2, where you create an appointment
        self.button_book_appointment = Button(self.frame1, width=45,
                                              text="(+) Book an appointment",
                                              command=self.new_appointment,
                                              font=("Arial", 13))

        self.button_book_appointment.pack(side="top")
        
        # button that takes you to frame 3, where you can view customers
        self.button_manage_customers = Button(self.frame1,    
                                              text="manage customers",
                                              command=self.manage_customers,
                                              width=45, font=("Arial", 13))
        self.button_manage_customers.pack(side="top")
        
        # button that takes you to frame 4, where you can view appointments
        self.button_view_appointments = Button(self.frame1,
                                               text="View Appointments",
                                               command=self.view_appointments,
                                               width=45, font=("Arial", 13))
        self.button_view_appointments.pack(side="top")

        # buttons that take you back ot the main screen for each frame
        self.button_main1 = Button(
            self.frame2, text="Back", command=self.show_main)
        self.button_main1.pack(side="bottom")

        self.button_main2 = Button(
            self.frame3, text="Back", command=self.show_main)
        self.button_main2.pack(side="bottom")

        self.button_main3 = Button(
            self.frame4, text="Back", command=self.show_main)
        self.button_main3.pack(side="bottom")

        # widgets for frame 2, where appointments are bookes

        # label that signifies to enter in customer information
        self.customer_info_label = Label(self.frame2,
                                         text="Customer information",
                                         width=45, font=("Arial", 8))
        self.customer_info_label.pack()
        
        # label that asks whether the customer has ever had an appointment
        # here or not
        self.returning_label = Label(self.frame2, text="Returning customer?",
                                     font=("Arial", 8))
        self.returning_label.pack()

        # checkbuttons to determine whether the customer has had an
        # appointment here before
        self.checkbutton_yes = Checkbutton(self.frame2, text="Yes",
                                           font=("Arial", 7),
                                           command=self.returning_customer_yes)
        self.checkbutton_no = Checkbutton(self.frame2, text="no",
                                          font=("Arial", 7),
                                          command=self.returning_customer_no)

        self.checkbutton_yes.pack()
        self.checkbutton_no.pack()
        
        # label that tells user to enter in the customer's name
        self.name_label = Label(self.frame2, text="Name:",
                                font=("Arial", 7))
        self.name_entry = Entry(self.frame2)
        self.name_label.pack()
        self.name_entry.pack()
        
        # label that tells the user to enter in the customer's email
        self.email_label = Label(self.frame2, text="Email Address",
                                 font=("Arial", 7))
        self.email_label.pack()
        self.email_entry = Entry(self.frame2)
        self.email_entry.pack()

        # label that tells the user to enter in the customer's phone number
        self.phone_label = Label(self.frame2, text="Phone Number",
                                 font=("Arial", 7))
        self.phone_label.pack()
        self.phone_entry = Entry(self.frame2)
        self.phone_entry.pack()

        # label that asks the user to provide appointment details of
        # the customer
        self.details_label = Label(self.frame2,
                                    text="Appointment Details",
                                    font=("Arial", 8))
        self.details_label.pack()
        
        # label that tells the user to input the service the customer
        # is getting
        self.service_label = Label(
            self.frame2, text="Service", font=(
                "Arial", 7))
        self.service_label.pack()

        self.service_values = ["Haircut and Trim", "Colour",
                               "Wash and Blow dry", "Styling"]

        self.combo = ttk.Combobox(self.frame2, values=self.service_values,
                                  state="readonly")
        self.combo.pack()
        
        # label that tells the user to input which stylist is assigned
        # to that customer
        self.stylist_label = Label(self.frame2, text="Stylist",
                                   font=("Arial", 7))
        self.stylist_label.pack()

        self.stylist_values = ["Stylist 1", "Stylist 2", "Stylist 3"]

        self.stylist_combo = ttk.Combobox(self.frame2,
                                          values=self.stylist_values,
                                          state="readonly")
        self.stylist_combo.pack()
        
        # label to tell the user to input the date of the customer's
        # appointment
        self.date_label = Label(self.frame2, text="Date", font=("Arial", 7))
        self.date_label.pack()

        # True means they're available
        self.month_values = ["January", "Febuary", "March", "April",
                             "May", "June", "July", "August", "September",
                             "October", "November", "December"]
        # user has to choose a month
        self.month_combo = ttk.Combobox(self.frame2, values=self.month_values,
                                        state="readonly")
        self.month_combo.pack()
    
        self.day_values = ["1", "2", "3", "4", "5", "6", "7", "8", "9",
                           "10", "11", "12", "13", "14", "15", "16", "17",
                           "18", "19", "20", "21", "22", "23", "24", "25",
                           "26", "27", "28", "29", "30", "31"]
        # user has to choose a day in the month
        self.day_combo = ttk.Combobox(self.frame2, values=self.day_values,
                                      state="readonly")
        self.day_combo.pack()

        self.year_values = ["2013", "2014", "2015",
                            "2016", "2017", "2018", "2019", "2020",
                            "2021", "2022", "2023", "2024", "2025",
                            "2026", "2027"]
        # user has to choose a year
        self.year_combo = ttk.Combobox(self.frame2, values=self.year_values,
                                       state="readonly")
        self.year_combo.pack()
        
        # label that tells the user to input the time at which the appointment
        # is going to take place
        self.time_label = Label(self.frame2, text="time",
                                font=("Arial", 7))
        self.time_label.pack()
        self.time_values = ["9:00 AM", "10:00 AM", "11:00 AM", "12:00 PM",
                            "1:00 PM", "2:00 PM",
                            "3:00 PM", "4:00 PM", "5:00 PM"]

        self.year_combo = ttk.Combobox(self.frame2, values=self.time_values,
                                       state="readonly")
        self.year_combo.pack()

        # button that confirms the appointment and acknowledges all the
        # entries, comboboxes, and checkboxes
        self.confirm_button = Button(self.frame2, text="confirm appointment",
                                     command=self.confirm_appointment)
        self.confirm_button.pack()

        # show the main screen automatically
        self.show_main()

    def show_main(self):
        # show the main frame
        self.frame1.tkraise()

    def manage_customers(self):
        # show the manage customers frame
        self.frame3.tkraise()

    def new_appointment(self):
        # show the book appointments frame
        self.frame2.tkraise()

    def view_appointments(self):
        # show the view appointments frame
        self.frame4.tkraise()

    def returning_customer_yes(self):
        # the customer has had an
        # appointment here before
        # https://www.geeksforgeeks.org/
        # python/python-tkinter-checkbutton-widget/
        # .deselect() automatically turns off a checkbutton
        self.checkbutton_no.deselect()

    def returning_customer_no(self):
        # the customer has never
        # had an appointment here before
        # https://www.geeksforgeeks.org/
        # python/python-tkinter-checkbutton-widget/
        # .deselect() automatically turns off a checkbutton
        self.checkbutton_yes.deselect()

    def confirm_appointment(self):
        # create an appointment after clicking the confirm 
        # appointment button

        # get the text entered in the entry boxes
        customer_name = self.name_entry.get()
        customer_email = self.email_entry.get()
        customer_number = self.phone_entry.get()
        customer_id = self.customer_database.customer_id()

        # get the service and style the cusgtomer wants
        customer_service = self.service_combo.get()
        customer_style = self.stylist_combo.get()

        # get the date and time of the appointment
        date_month = self.month_combo.get()
        date_day = self.day_combo.get()
        date_year = self.year_combo.get()
        date_time = self.time_combo.get()

        # user has to input values or else an appointment wont be made
        if (
            not customer_name
            or not customer_email
            or not customer_number
            or not customer_service
            or not customer_style
            or not date_month
            or not date_day
            or not date_year
            or not date_time
        ):
            # messagebox.showwarning() displays a popup that
            # shows a warning to the user.
            # https://www.geeksforgeeks.org/python/python
            # -tkinter-messagebox-widget/
            messagebox.showwarning("show warning",
                                   "Please provide proper input")
        else:
            # create the appointment and customer
            appointment_date = [date_month, date_day, date_year]
            customer = Customer(
                customer_id,
                customer_name,
                customer_email,
                customer_number)
            appointment = Appointment(appointment_date, date_time, customer,
                                      customer_service, customer_style)
            # checks if there's already an appointment at this specific time
            # and date with the same stylist
            already_booked = False
            
            # loop through every appointment to check if the slot is
            # available
            for appoint in self.all_appointments:
                if (
                    customer_style == appoint.stylist
                    and appointment_date == appoint.date
                    and date_time == appoint.time
                ):
                    # messagebox.showwarning() displays a popup that
                    # shows a warning to the user.
                    # https://www.geeksforgeeks.org/python/python
                    # -tkinter-messagebox-widget/
                    # show this if the slot isn't available
                    messagebox.showwarning("show warning",
                        "an appointment cannot be made "
                        "since this slot is already taken.")
                    already_booked = True
                    
            # if the slot is available
            if not already_booked:
                # messagebox.showinfo() displays a popup that
                # shows a message to the user.
                # https://www.geeksforgeeks.org/python/python
                # -tkinter-messagebox-widget/
                # let the user know an appointment has been successfully
                # made.
                messagebox.showinfo("show info", "An appointment has been created!")

                # don't re-add their name on the customer's table if they are
                # a returning customer
                if not self.returning_customer:
                    self.customer_database.add_customer(customer)
                    self.customer_screen.display_new_customer(customer)
                    
                # add the appointment to the view appointments frame
                self.all_appointments.append(appointment)
                self.view_appointment_screen.display_appointments()

                # send the user back to the home page
                self.frame1.tkraise()


window = Window(root)
root.mainloop()
