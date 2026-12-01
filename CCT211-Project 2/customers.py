import os
from tkinter import Label, Frame, Button, Tk, Menu
from PIL import Image

class Customer:
    def __init__(self, id, name, email, number):
        self.id = id
        self.name = name
        self.email = email
        self.number = number
        # whether or not the customer has been hee twice
        self.again = False

    def has_returned(self):
        self.again = True

    def update_email(self, new_email):
        # changing email
        self.email = new_email

    def update_number(self, new_number):
        # changing number
        self.number = new_number
   
