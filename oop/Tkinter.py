from tkinter import *
from tkinter import ttk
root = Tk()
frm = ttk.Frame(root, padding=100)
frm.grid()
ttk.Label(frm, text="Hello World    Python 9!").grid(column=0, row=0)
ttk.Button(frm, text="Remove", command=root.destroy).grid(column=1, row=0)
root.mainloop()

# basic SQLlite (database create , tabel, inset, update, delete) CRUD
# todo app => create, read, update, delete