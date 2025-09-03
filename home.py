import tkinter as tk
from booking import booking_page
from reservations import reservation_page 
class HomePage(tk.Frame):
    def __init__(self,parent):
        super().__init__(parent)
        tk.Label(self, text="Flight Reservation System", font=("Arial", 18)).pack(pady=20)

        tk.Button(self, text="Book a Flight", width=20, command=lambda: booking_page(parent)).pack(pady=10)
        tk.Button(self, text="View Reservations", width=20, command=lambda:reservation_page(parent)).pack(pady=10)