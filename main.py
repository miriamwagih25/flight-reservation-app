import tkinter as tk
from home import HomePage
import database

def run_app():
    root=tk.Tk()
    root.title("flight reservation app")
    root.geometry("800x600")
    app= HomePage(root)
    app.pack(expand=True,fill="both")
    root.mainloop()
if __name__=="__main__":
   database.connect()
   run_app()