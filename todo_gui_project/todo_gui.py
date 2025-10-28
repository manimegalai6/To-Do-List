import tkinter as tk
from tkinter import messagebox

tasks = {}
task_id = 1

def add_task():
    global task_id
    t = task_entry.get().strip()
    if t:
        tasks[task_id] = t
        task_listbox.insert(tk.END, f"{task_id}. {t}")
        task_entry.delete(0, tk.END)
        task_id += 1
    else:
        messagebox.showwarning("Error", "Enter a task!")

def delete_task():
    try:
        sel = task_listbox.curselection()[0]
        val = task_listbox.get(sel)
        tid = int(val.split('.')[0])
        del tasks[tid]
        task_listbox.delete(sel)
    except:
        messagebox.showwarning("Error", "Select a task to delete!")

def view_tasks():
    if not tasks:
        messagebox.showinfo("Tasks", "No tasks.")
    else:
        messagebox.showinfo("Tasks", "\n".join([f"{i}. {t}" for i,t in tasks.items()]))

root = tk.Tk()
root.title("To-Do List")
root.geometry("400x400")

tk.Label(root, text="To-Do List", font=("Arial",18,"bold")).pack(pady=10)
task_entry = tk.Entry(root, width=30, font=("Arial",14))
task_entry.pack(pady=10)

tk.Button(root, text="Add", command=add_task, bg="green", fg="white").pack(pady=5)
tk.Button(root, text="Delete", command=delete_task, bg="red", fg="white").pack(pady=5)
tk.Button(root, text="View All", command=view_tasks, bg="blue", fg="white").pack(pady=5)

task_listbox = tk.Listbox(root, width=40, height=10, font=("Arial",12))
task_listbox.pack(pady=10)

root.mainloop()