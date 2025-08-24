# pack place , grid layouts position the widgets
import tkinter as Tk
from tkinter import messagebox
from tkinter import ttk
root = Tk.Tk()
root.configure(background="lightblue", padx=50, pady=50)
root.title("Todo Application")
root.geometry("500x500")




# database configuration and connection
import sqlite3
conn = sqlite3.connect("todo.db")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS todo (id INTEGER PRIMARY KEY AUTOINCREMENT, task TEXT, status TEXT)")

def add_task():
    task_name = taskname.get()     
    status_val = status_var.get()
    if task_name.strip() == "": 
        messagebox.showwarning("Warning", "Task cannot be empty!")
        return
    try:
        cursor.execute("INSERT INTO todo (task, status) VALUES (?, ?)", (task_name, status_val))
        conn.commit()
        messagebox.showinfo("Success", "Task added successfully!")
        load_tasks() 
    except Exception as e:
        messagebox.showerror("Error", f"Failed to add task!\n{e}")

def load_tasks():
    for row in task_table.get_children():  # clear old rows
        task_table.delete(row)

    cursor.execute("SELECT * FROM todo")
    rows = cursor.fetchall()
    for row in rows:
        task_table.insert("", "end", values=row)



taklabel = Tk.Label(root, text="Task", background="lightblue").grid(row=0, column=0, padx=10, pady=10,sticky="e")
taskname = Tk.Entry(root)
taskname.grid(row=0, column=1, pady=10, padx=10, sticky="we")

status_var = Tk.StringVar(root)
status_var.set("Pending") 

statusoption = ["Pending", "Ongoing" , "Completed", "Cancelled"]
statuslabel = Tk.Label(root, text="Status", background="lightblue").grid(row=1, column=0, padx=10, pady=10, sticky="e")
status = Tk.OptionMenu(root, status_var, *statusoption)
status.grid(row=1, column=1, padx=10, pady=10, sticky="we")

submit_btn = Tk.Button(root, text="Submit", background="green", command=add_task).grid(row=2, column=0, columnspan=2, padx=10, pady=10, sticky="we")


# Table to show tasks
task_table = ttk.Treeview(root, columns=("ID", "Task", "Status"), show="headings")
task_table.heading("ID", text="ID")
task_table.heading("Task", text="Task")
task_table.heading("Status", text="Status")

task_table.column("ID", width=50, anchor="center")
task_table.column("Task", width=250, anchor="w")
task_table.column("Status", width=100, anchor="center")

task_table.grid(row=3, column=0, columnspan=2, pady=20, sticky="nsew")

# Make table expandable
root.grid_rowconfigure(3, weight=1)
root.grid_columnconfigure(1, weight=1)
load_tasks() 
root.mainloop()

  