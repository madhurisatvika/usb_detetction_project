# import tkinter as tk
# from tkinter import messagebox

# def show_alert(message):
#     root = tk.Tk()
#     root.withdraw()
#     messagebox.showwarning("USB Security Alert", message)
#     root.destroy()

import tkinter as tk
from tkinter import messagebox

def show_alert(message):
    root = tk.Tk()
    root.withdraw()
    messagebox.showwarning("USB Security Alert", message)
    root.destroy()