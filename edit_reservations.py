import tkinter as tk
import sqlite3

def edit_page(parent, reservation_id):
    for widget in parent.winfo_children():
        widget.destroy()

    conn = sqlite3.connect("flights.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM reservations WHERE id=?", (reservation_id,))
    row = cursor.fetchone()
    conn.close()

    if not row:
        tk.Label(parent, text="Reservation not found.").pack()
        return

    tk.Label(parent, text="Edit Reservation", font=("Arial", 16)).pack(pady=10)

    labels = ["Name", "Flight Number", "Departure", "Destination", "Date", "Seat Number"]
    entries = {}
    values = row[1:]  

    for label_text, value in zip(labels, values):
        tk.Label(parent, text=label_text).pack()
        entry = tk.Entry(parent)
        entry.insert(0, value)
        entry.pack()
        entries[label_text.lower().replace(" ", "_")] = entry

    def save_changes():
        conn = sqlite3.connect("flights.db")
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE reservations
            SET name=?, flight_number=?, departure=?, destination=?, date=?, seat_number=?
            WHERE id=?
        """, (
            entries["name"].get(),
            entries["flight_number"].get(),
            entries["departure"].get(),
            entries["destination"].get(),
            entries["date"].get(),
            entries["seat_number"].get(),
            reservation_id
        ))
        conn.commit()
        conn.close()
        go_back()

    def go_back():
        from reservations import reservation_page
        reservation_page(parent)

    tk.Button(parent, text="Save Changes", command=save_changes).pack(pady=10)
    tk.Button(parent, text="Cancel", command=go_back).pack()
