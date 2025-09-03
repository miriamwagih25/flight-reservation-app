import tkinter as tk
import sqlite3
def booking_page(parent):
    for widget in parent.winfo_children():
        widget.destroy()
    def submit():
        conn= sqlite3.connect("flights.db")
        cursor=conn.cursor()
        insert_user_data= """
            INSERT INTO reservations (name, flight_number, departure, destination, date, seat_number)
            VALUES (?, ?, ?, ?, ?, ?)
        """
        user_data= (name_entry.get(),
                    flight_number_entry.get(),
                    departure_entry.get(),
                    destination_entry.get(),
                    date_entry.get(),
                    seat_number_entry.get()
        )
        cursor.execute(insert_user_data,user_data)
        conn.commit()
        conn.close()
        back_to_home()
    def back_to_home():
         from home import HomePage
         for widget in parent.winfo_children():
            widget.destroy()
         HomePage(parent).pack(expand=True, fill="both")
            
 

    tk.Label(parent, text="Book a Flight", font=("Arial", 16)).pack(pady=10)

    entries = {}
    for label_text in ["Name", "Flight Number", "Departure", "Destination", "Date", "Seat Number"]:
        tk.Label(parent, text=label_text).pack()
        entry = tk.Entry(parent)
        entry.pack()
        entries[label_text.lower().replace(" ", "_")] = entry

    name_entry = entries["name"]
    flight_number_entry = entries["flight_number"]
    departure_entry = entries["departure"]
    destination_entry = entries["destination"]
    date_entry = entries["date"]
    seat_number_entry = entries["seat_number"]

    tk.Button(parent, text="Submit", command=submit).pack(pady=10)
    tk.Button(parent, text="Back", command=back_to_home).pack()
        
