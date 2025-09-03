import tkinter as tk
import sqlite3


def reservation_page(parent):
    for widget in parent.winfo_children():
        widget.destroy()
    def back_to_home():
        from home import HomePage
        for widget in parent.winfo_children():
            widget.destroy()
        HomePage(parent).pack(expand=True, fill="both")

    tk.Label(parent, text="All Reservations", font=("Arial", 16)).pack(pady=10)

    conn = sqlite3.connect("flights.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM reservations")
    rows = cursor.fetchall()
    conn.close()

    def delete_reservation(parent,reservation_id):
        conn = sqlite3.connect("flights.db")
        cursor = conn.cursor()
        cursor.execute("DELETE FROM reservations WHERE id=?", (reservation_id,))
        conn.commit()
        conn.close()
        reservation_page(parent)

    from edit_reservations import edit_page

    for row in rows:
       text = f"ID: {row[0]} | Name: {row[1]} | Flight: {row[2]} | Departure: {row[3]} | Destination: {row[4]} | Date: {row[5]} | seat no: {row[6]}"
       frame = tk.Frame(parent)
       frame.pack(pady=2, anchor="w")
       tk.Label(frame, text=text).pack(side=tk.LEFT)
       tk.Button(frame, text="Edit", command=lambda r=row:edit_page(parent, r[0])).pack(side=tk.LEFT, padx=5)
       tk.Button(frame, text="Delete", command=lambda r=row: delete_reservation(parent, r[0])).pack(side=tk.LEFT, padx=5)

       
    tk.Button(parent, text="Back", command=back_to_home).pack(pady=10)
          