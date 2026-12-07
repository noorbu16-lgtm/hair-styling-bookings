import os
import tkinter as tk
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
        self.all_appointments = []

        mainframe = Frame(master)
        mainframe.pack()

        master.title("Salon Name")
        # make the screen 640x480 big
        master.geometry("640x480")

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

        self.view_appointment_screen = Appointment_Window(
            self.frame4, self.all_appointments)
        self.view_appointment_screen.pack(fill="both", expand=True)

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

        self.button_book_appointment = Button(self.frame1, width=45,
                                              text="(+) Book an appointment",
                                              command=self.new_appointment,
                                              font=("Arial", 13))

        self.button_book_appointment.pack(side="top")

        self.button_manage_customers = Button(self.frame1,
                                              text="manage customers",
                                              command=self.manage_customers,
                                              width=45, font=("Arial", 13))
        self.button_manage_customers.pack(side="top")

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

        self.customer_info_label = Label(self.frame2,
                                         text="Customer information",
                                         width=45, font=("Arial", 8))
        self.customer_info_label.pack()
        self.returning_label = Label(self.frame2, text="Returning customer?",
                                     font=("Arial", 8))
        self.returning_label.pack()

        self.checkbutton_yes = Checkbutton(self.frame2, text="Yes",
                                           font=("Arial", 7),
                                           command=self.returning_customer_yes)
        self.checkbutton_no = Checkbutton(self.frame2, text="no",
                                          font=("Arial", 7),
                                          command=self.returning_customer_no)

        self.checkbutton_yes.pack()
        self.checkbutton_no.pack()

        self.name_label = Label(self.frame2, text="Name:",
                                font=("Arial", 7))
        self.name_entry = Entry(self.frame2)
        self.name_label.pack()
        self.name_entry.pack()

        self.email_label = Label(self.frame2, text="Email Address",
                                 font=("Arial", 7))
        self.email_label.pack()
        self.email_entry = Entry(self.frame2)
        self.email_entry.pack()

        self.appointment_details_label = Label(self.frame2,
                                               text="Appointment details",
                                               font=("Arial", 8))
        self.appointment_details_label.pack()

        self.service_label = Label(
            self.frame2, text="Service", font=(
                "Arial", 7))
        self.service_label.pack()

        self.service_values = ["Haircut and Trim", "Colour",
                               "Wash and Blow dry", "Styling"]

        self.combo = ttk.Combobox(self.frame2, values=self.service_values,
                                  state="readonly")
        self.combo.pack()

        self.stylist_label = Label(self.frame2, text="Stylist",
                                   font=("Arial", 7))
        self.stylist_label.pack()

        # True means they're available
        self.stylist_values = ["Stylist 1", "Stylist 2", "Stylist 3"]

        self.stylist_combo = ttk.Combobox(self.frame2,
                                          values=self.stylist_values,
                                          state="readonly")
        self.stylist_combo.pack()

        self.date_label = Label(self.frame2, text="Date", font=("Arial", 7))
        self.date_label.pack()

        # True means they're available
        self.month_values = ["January", "Febuary", "March", "April",
                             "May", "June", "July", "August", "September",
                             "October", "November", "December"]

        self.month_combo = ttk.Combobox(self.frame2, values=self.month_values,
                                        state="readonly")
        self.month_combo.pack()

        self.day_values = ["1", "2", "3", "4", "5", "6", "7", "8", "9",
                           "10", "11", "12", "13", "14", "15", "16", "17",
                           "18", "19", "20", "21", "22", "23", "24", "25",
                           "26", "27", "28", "29", "30", "31"]

        self.day_combo = ttk.Combobox(self.frame2, values=self.day_values,
                                      state="readonly")
        self.day_combo.pack()

        self.year_values = ["2013", "2014", "2015",
                            "2016", "2017", "2018", "2019", "2020",
                            "2021", "2022", "2023", "2024", "2025",
                            "2026", "2027"]

        self.year_combo = ttk.Combobox(self.frame2, values=self.year_values,
                                       state="readonly")
        self.year_combo.pack()

        self.time_label = Label(self.frame2, text="time",
                                font=("Arial", 7))
        self.time_label.pack()
        self.time_values = ["9:00 AM", "10:00 AM", "11:00 AM", "12:00 PM",
                            "1:00 PM", "2:00 PM",
                            "3:00 PM", "4:00 PM", "5:00 PM"]

        self.year_combo = ttk.Combobox(self.frame2, values=self.time_values,
                                       state="readonly")
        self.year_combo.pack()

        self.entry_label = Label(self.frame2, text="Extra information:",
                                 font=("Arial", 7))
        self.entry_label.pack()

        self.extra_entry = Entry(self.frame2)
        self.extra_entry.pack()

        self.confirm_button = Button(self.frame2, text="confirm appointment")
        self.confirm_button.pack()

        # show the main screen automatically
        self.show_main()

    def show_main(self):
        self.frame1.tkraise()

    def manage_customers(self):
        self.frame3.tkraise()

    def new_appointment(self):
        self.frame2.tkraise()

    def view_appointments(self):
        self.frame4.tkraise()

    def returning_customer_yes(self):
        # https://www.geeksforgeeks.org/
        # python/python-tkinter-checkbutton-widget/
        # .deselect() automatically turns off a checkbutton
        self.checkbutton_no.deselect()

    def returning_customer_no(self):
        # https://www.geeksforgeeks.org/
        # python/python-tkinter-checkbutton-widget/
        # .deselect() automatically turns off a checkbutton
        self.checkbutton_yes.deselect()

    def confirm_appointment(self):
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
            messagebox.showwarning("Please provide proper input")
        else:
            appointment_date = [date_month, date_day, date_year]
            customer = Customer(
                customer_id,
                customer_name,
                customer_email,
                customer_number)
            appointment = Appointment(appointment_date, date_time, customer,
                                      customer_service, customer_style)
            already_booked = False

            for appoint in self.all_appointments:
                if (
                    customer_style == appoint.stylist
                    and appointment_date == appoint.date
                    and date_time == appoint.time
                ):
                    messagebox.showwarning(
                        "an appointment cannot be made "
                        "since this slot is already taken.")
                    already_booked = True

            if not already_booked:
                print("your appointment has been created!")

                # don't re-add their name on the customer's table if they are
                # a returning customer
                if not self.returning_customer:
                    self.customer_database.add_customer(customer)
                    self.customer_screen.display_new_customer(customer)

                self.all_appointments.append(appointment)
                self.view_appointment_screen.display_appointments()

                self.frame1.tkraise()


window = Window(root)
root.mainloop()
