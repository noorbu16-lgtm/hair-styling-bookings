import os
from tkinter import Label, Frame, Button, Tk, Menu
from PIL import Image


class Appointment:
    def __init__(self, date, time, customer, service, stylist, extra):

        self.date = date
        self.time = time
        self.customer = customer
        self.service = service
        self.stylist = stylist
        self.extra = extra

    def change_date(self, new_date):
        self.date = new_date

    def change_time(self, new_time):
        self.time = new_time
