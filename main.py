import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3
from datetime import datetime

# ================= DATABASE =================
conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    subject TEXT,
    priority TEXT,
    deadline TEXT,
    reminder TEXT,
    notes TEXT,
    status TEXT
)
""")
conn.commit()

# ================= MAIN WINDOW =================
root = tk.Tk()
root.title("Smart Assignment Tracker")
root.geometry("1000x600")
root.resizable(False, False)

# ================= SIDEBAR =================
sidebar = tk.Frame(root, bg="#1E3A8A", width=200)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

tk.Label(sidebar, text="SMART\nTRACKER",
         bg="#1E3A8A", fg="white",
         font=("Arial", 18, "bold")).pack(pady=20)

# 👉 NAV BUTTONS (THIS WAS MISSING)
tk.Button(sidebar, text="Dashboard", width=20, command=lambda: show_dashboard()).pack(pady=5)
tk.Button(sidebar, text="Add Task", width=20, command=lambda: show_add_task()).pack(pady=5)
tk.Button(sidebar, text="View Tasks", width=20, command=lambda: show_view_page()).pack(pady=5)

# ================= CONTENT =================
content = tk.Frame(root, bg="#F4F6F9")
content.pack(side="right", fill="both", expand=True)

def clear_content():
    for widget in content.winfo_children():
        widget.destroy()

# ================= DASHBOARD =================
def show_dashboard():
    clear_content()

    tk.Label(content, text="Dashboard", font=("Arial", 24, "bold"),
             bg="#F4F6F9").pack(pady=20)

    cursor.execute("SELECT COUNT(*) FROM tasks WHERE status='Pending'")
    pending = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM tasks WHERE status='Completed'")
    completed = cursor.fetchone()[0]

    tk.Label(content, text=f"Pending Tasks: {pending}",
             bg="#F4F6F9", font=("Arial", 16)).pack(pady=10)

    tk.Label(content, text=f"Completed Tasks: {completed}",
             bg="#F4F6F9", font=("Arial", 16)).pack(pady=10)

# ================= ADD TASK =================
def show_add_task():
    clear_content()

    tk.Label(content, text="➕ Add New Task",
             font=("Arial", 22, "bold"), bg="#F4F6F9").pack(pady=10)

    form = tk.Frame(content, bg="white", padx=20, pady=20)
    form.pack(pady=10)

    global entry_title, entry_subject, entry_deadline
    global priority_var, reminder_var, notes_box

    tk.Label(form, text="Task Title", bg="white").grid(row=0, column=0, sticky="w")
    entry_title = tk.Entry(form, width=35)
    entry_title.grid(row=0, column=1)

    tk.Label(form, text="Subject", bg="white").grid(row=1, column=0, sticky="w")
    entry_subject = tk.Entry(form, width=35)
    entry_subject.grid(row=1, column=1)

    tk.Label(form, text="Priority", bg="white").grid(row=2, column=0, sticky="w")
    priority_var = tk.StringVar(value="Medium")
    ttk.Combobox(form, textvariable=priority_var,
                 values=["High", "Medium", "Low"],
                 state="readonly", width=32).grid(row=2, column=1)

    tk.Label(form, text="Deadline (YYYY-MM-DD)", bg="white").grid(row=3, column=0, sticky="w")
    entry_deadline = tk.Entry(form, width=35)
    entry_deadline.grid(row=3, column=1)

    tk.Label(form, text="Reminder", bg="white").grid(row=4, column=0, sticky="w")
    reminder_var = tk.StringVar(value="1 Day Before")
    ttk.Combobox(form, textvariable=reminder_var,
                 values=["None", "1 Day Before", "2 Days Before", "1 Week Before"],
                 state="readonly", width=32).grid(row=4, column=1)

    tk.Label(form, text="Notes", bg="white").grid(row=5, column=0, sticky="w")
    notes_box = tk.Text(form, width=26, height=5)
    notes_box.grid(row=5, column=1)

    def add_task():
        title = entry_title.get().strip()
        subject = entry_subject.get().strip()
        deadline = entry_deadline.get().strip()

        if not title or not subject or not deadline:
            messagebox.showerror("Error", "Please fill required fields")
            return

        try:
            datetime.strptime(deadline, "%Y-%m-%d")
        except:
            messagebox.showerror("Error", "Use YYYY-MM-DD format")
            return

        cursor.execute("""
            INSERT INTO tasks (title, subject, priority, deadline, reminder, notes, status)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (title, subject, priority_var.get(),
              deadline, reminder_var.get(),
              notes_box.get("1.0", tk.END).strip(),
              "Pending"))

        conn.commit()
        messagebox.showinfo("Success", "Task added!")
        show_dashboard()

    tk.Button(content, text="Save Task",
              bg="#2563EB", fg="white",
              command=add_task).pack(pady=10)

# ================= VIEW TASKS =================
def show_view_page():
    clear_content()

    tk.Label(content, text="📂 View Tasks",
             font=("Arial", 24, "bold"),
             bg="#F4F6F9").pack(pady=10)

    cursor.execute("SELECT * FROM tasks ORDER BY id DESC")
    tasks = cursor.fetchall()

    if not tasks:
        tk.Label(content, text="No tasks found",
                 bg="#F4F6F9").pack()
        return

    for task in tasks:
        card = tk.Frame(content, bg="white", pady=10, padx=10)
        card.pack(fill="x", pady=5)

        tk.Label(card, text=f"{task[1]} - {task[2]}",
                 font=("Arial", 14, "bold"), bg="white").pack(anchor="w")

        tk.Label(card, text=f"Deadline: {task[4]} | Status: {task[7]}",
                 bg="white").pack(anchor="w")

        def complete(tid=task[0]):
            cursor.execute("UPDATE tasks SET status='Completed' WHERE id=?", (tid,))
            conn.commit()
            show_view_page()

        def delete(tid=task[0]):
            cursor.execute("DELETE FROM tasks WHERE id=?", (tid,))
            conn.commit()
            show_view_page()

        tk.Button(card, text="Complete", bg="green", fg="white",
                  command=complete).pack(side="left", padx=5)

        tk.Button(card, text="Delete", bg="red", fg="white",
                  command=delete).pack(side="left")

# ================= START =================
show_dashboard()
root.mainloop()