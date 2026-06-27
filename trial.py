import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3
from datetime import datetime

try:
    from tkcalendar import Calendar
except ImportError:
    Calendar = None  # Fallback kung sakaling hindi pa nai-install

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
root.geometry("1050x650")
root.resizable(False, False)
root.configure(bg="#F4F6F9")


# ================= BACKGROUND REMINDER SYSTEM =================
def check_reminders():
    """Checks pending tasks and triggers alert pop-ups if deadlines match criteria."""
    cursor.execute("SELECT title, deadline, reminder FROM tasks WHERE status='Pending'")
    tasks = cursor.fetchall()

    today = datetime.today().date()

    for title, deadline_str, reminder_type in tasks:
        try:
            deadline = datetime.strptime(deadline_str, "%Y-%m-%d").date()
            days_left = (deadline - today).days

            # Trigger conditions batay sa nakasave na choice ng user
            if reminder_type == "1 Day Before" and days_left == 1:
                messagebox.showinfo("🚨 Task Reminder", f"'{title}' is due tomorrow!")
            elif reminder_type == "2 Days Before" and days_left == 2:
                messagebox.showinfo("🚨 Task Reminder", f"'{title}' is due in 2 days!")
            elif reminder_type == "1 Week Before" and days_left == 7:
                messagebox.showinfo("🚨 Task Reminder", f"'{title}' is due in exactly 1 week!")
            elif days_left < 0:
                # Alert kapag overdue na ang task
                messagebox.showwarning("⚠️ Overdue Alert", f"'{title}' is already OVERDUE by {abs(days_left)} day(s)!")
        except ValueError:
            continue  # Laktawan kung mali ang date format na nakasave


# ================= SIDEBAR =================
sidebar = tk.Frame(root, bg="#0F172A", width=220)  # Match color palette
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

# App Title Icon/Label Placeholders
tk.Label(sidebar, text="📚 SMART\nTRACKER", bg="#0F172A", fg="white",
         font=("Arial", 16, "bold"), justify="center").pack(pady=(30, 40))


# Modern Sidebar Buttons Styling
def create_nav_btn(text, cmd):
    btn = tk.Button(sidebar, text=text, bg="#0F172A", fg="#94A3B8", font=("Arial", 11, "bold"),
                    cursor="hand2", anchor="w", padx=20, pady=10, command=cmd)
    btn.pack(fill="x", padx=10, pady=2)

    # Hover Effects
    btn.bind("<Enter>", lambda e: btn.config(bg="#1E293B", fg="white"))
    btn.bind("<Leave>", lambda e: btn.config(bg="#0F172A", fg="#94A3B8"))
    return btn


# ================= CONTENT FRAME =================
content = tk.Frame(root, bg="#F8FAFC")
content.pack(side="right", fill="both", expand=True)


def clear_content():
    for widget in content.winfo_children():
        widget.destroy()


# ================= DASHBOARD VIEW =================
def show_dashboard():
    clear_content()
    check_reminders()  # Patakbuhin ang alert system tuwing papasok sa dashboard

    # Header section
    header_frame = tk.Frame(content, bg="#F8FAFC")
    header_frame.pack(fill="x", padx=30, pady=(20, 10))

    tk.Label(header_frame, text="Smart Assignment Tracker", font=("Arial", 22, "bold"),
             bg="#F8FAFC", fg="#0F172A").pack(anchor="w")
    tk.Label(header_frame, text="Manage your assignments efficiently.", font=("Arial", 11),
             bg="#F8FAFC", fg="#64748B").pack(anchor="w", pady=(2, 10))

    # Stats Calculation
    cursor.execute("SELECT COUNT(*) FROM tasks WHERE status='Pending'")
    pending_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM tasks WHERE status='Completed'")
    completed_count = cursor.fetchone()[0]

    # Overdue Calculation (Pending at lumampas na sa kasalukuyang petsa)
    today_str = datetime.today().strftime("%Y-%m-%d")
    cursor.execute("SELECT COUNT(*) FROM tasks WHERE status='Pending' AND deadline < ?", (today_str,))
    overdue_count = cursor.fetchone()[0]

    # --- CARDS CONTAINER ---
    cards_frame = tk.Frame(content, bg="#F8FAFC")
    cards_frame.pack(fill="x", padx=30, pady=10)

    # Styling helper for Metric Cards (Tulad ng nasa picture)
    def make_card(parent, title, value, color, col_idx):
        card = tk.Frame(parent, bg="white", bd=1, relief="solid", highlightthickness=0, colormap="new")
        card.config(highlightbackground="#E2E8F0", bd=0)
        card.grid(row=0, column=col_idx, padx=10, pady=5, sticky="nsew")
        parent.grid_columnconfigure(col_idx, weight=1)

        # Inner padding frame
        pad = tk.Frame(card, bg="white", padx=25, pady=20)
        pad.pack(fill="both", expand=True)

        lbl_val = tk.Label(pad, text=str(value), font=("Arial", 24, "bold"), fg="#0F172A", bg="white")
        lbl_val.pack(side="right", padx=10)

        lbl_title = tk.Label(pad, text=title, font=("Arial", 12, "bold"), fg=color, bg="white")
        lbl_title.pack(side="left", anchor="w")

    make_card(cards_frame, "📋 Pending", pending_count, "#2563EB", 0)
    make_card(cards_frame, "✅ Completed", completed_count, "#16A34A", 1)
    make_card(cards_frame, "⚠️ Overdue", overdue_count, "#DC2626", 2)

    # --- CALENDAR INTEGRATION ---
    calendar_section = tk.Frame(content, bg="white", bd=0, highlightbackground="#E2E8F0", highlightthickness=1)
    calendar_section.pack(fill="both", expand=True, padx=40, pady=(20, 30))

    cal_title = tk.Frame(calendar_section, bg="white", padx=15, pady=10)
    cal_title.pack(fill="x")
    tk.Label(cal_title, text="📅 Calendar Schedule", font=("Arial", 12, "bold"), bg="white", fg="#0F172A").pack(
        side="left")

    if Calendar:
        # Render dynamic tkcalendar library view
        cal = Calendar(calendar_section, selectmode='day',
                       background='#0F172A', foreground='white',
                       headersbackground='#F1F5F9', headersforeground='#0F172A',
                       selectbackground='#2563EB', normalbackground='white',
                       font="Arial 10")
        cal.pack(fill="both", expand=True, padx=15, pady=(0, 15))
    else:
        # Fallback view kapag walang internet / hindi na-install ang library
        fallback_frame = tk.Frame(calendar_section, bg="#F8FAFC", pady=40)
        fallback_frame.pack(fill="both", expand=True)
        tk.Label(fallback_frame,
                 text="(Please run 'pip install tkcalendar' to render the dynamic interactive view here)",
                 font=("Arial", 10, "italic"), fg="#64748B", bg="#F8FAFC").pack()


# ================= ADD TASK VIEW =================
def show_add_task():
    clear_content()

    tk.Label(content, text="➕ Add New Assignment", font=("Arial", 20, "bold"),
             bg="#F4F6F9", fg="#0F172A").pack(anchor="w", padx=40, pady=(30, 5))
    tk.Label(content, text="Fill out the project fields down below.", font=("Arial", 10),
             bg="#F4F6F9", fg="#64748B").pack(anchor="w", padx=40, pady=(0, 15))

    form = tk.Frame(content, bg="white", padx=30, pady=30, bd=0, highlightbackground="#E2E8F0", highlightthickness=1)
    form.pack(fill="x", padx=40, pady=10)

    global entry_title, entry_subject, entry_deadline, priority_var, reminder_var, notes_box

    # Grid alignment helpers
    def create_form_row(label_text, row_idx, is_widget=None):
        tk.Label(form, text=label_text, font=("Arial", 10, "bold"), bg="white", fg="#334155").grid(row=row_idx,
                                                                                                   column=0, sticky="w",
                                                                                                   pady=8, padx=(0, 20))
        if is_widget: return is_widget
        entry = tk.Entry(form, font=("Arial", 10), width=45, bd=1, relief="solid", highlightthickness=0)
        entry.grid(row=row_idx, column=1, sticky="w", pady=8)
        return entry

    entry_title = create_form_row("Task Title *", 0)
    entry_subject = create_form_row("Subject / Course *", 1)

    priority_var = tk.StringVar(value="Medium")
    p_combo = ttk.Combobox(form, textvariable=priority_var, values=["High", "Medium", "Low"], state="readonly",
                           width=43)
    p_combo.grid(row=2, column=1, sticky="w", pady=8)
    create_form_row("Priority Level", 2, p_combo)

    entry_deadline = create_form_row("Deadline (YYYY-MM-DD) *", 3)
    entry_deadline.insert(0, datetime.today().strftime("%Y-%m-%d"))

    reminder_var = tk.StringVar(value="1 Day Before")
    r_combo = ttk.Combobox(form, textvariable=reminder_var,
                           values=["None", "1 Day Before", "2 Days Before", "1 Week Before"], state="readonly",
                           width=43)
    r_combo.grid(row=4, column=1, sticky="w", pady=8)
    create_form_row("Reminder Period", 4, r_combo)

    notes_box = tk.Text(form, width=45, height=4, font=("Arial", 10), bd=1, relief="solid")
    notes_box.grid(row=5, column=1, sticky="w", pady=8)
    create_form_row("Additional Notes", 5, notes_box)

    def save_task_action():
        title = entry_title.get().strip()
        subject = entry_subject.get().strip()
        deadline = entry_deadline.get().strip()

        if not title or not subject or not deadline:
            messagebox.showerror("Error", "Required fields (*) cannot be empty!")
            return
        try:
            datetime.strptime(deadline, "%Y-%m-%d")
        except:
            messagebox.showerror("Format Error", "Please use the correct YYYY-MM-DD format.")
            return

        cursor.execute("""
            INSERT INTO tasks (title, subject, priority, deadline, reminder, notes, status)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (title, subject, priority_var.get(), deadline, reminder_var.get(), notes_box.get("1.0", tk.END).strip(),
              "Pending"))
        conn.commit()
        messagebox.showinfo("Success", "Task successfully saved to logs!")
        show_dashboard()

    tk.Button(content, text="💾 Save Assignment", bg="#2563EB", fg="white", font=("Arial", 11, "bold"),
              padx=20, pady=8, bd=0, cursor="hand2", command=save_task_action).pack(pady=20, padx=40, anchor="e")


# ================= VIEW TASKS VIEW =================
def show_view_page():
    clear_content()

    tk.Label(content, text="📂 Active Task Notebook", font=("Arial", 20, "bold"),
             bg="#F4F6F9", fg="#0F172A").pack(anchor="w", padx=40, pady=(30, 20))

    # Main Scrollable canvas container for lists
    canvas = tk.Canvas(content, bg="#F4F6F9", borderwidth=0, highlightthickness=0)
    scrollbar = ttk.Scrollbar(content, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas, bg="#F4F6F9")

    scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw", width=750)
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True, padx=(40, 10))
    scrollbar.pack(side="right", fill="y")

    cursor.execute("SELECT * FROM tasks ORDER BY deadline ASC")  # Sort by closest deadline
    tasks = cursor.fetchall()

    if not tasks:
        tk.Label(scrollable_frame, text="No active assignments logged yet.", font=("Arial", 12), bg="#F4F6F9",
                 fg="#64748B").pack(pady=40)
        return

    today = datetime.today().date()

    for task in tasks:
        # Dynamic color coding evaluation indicators
        status = task[7]
        try:
            deadline_date = datetime.strptime(task[4], "%Y-%m-%d").date()
            days_left = (deadline_date - today).days
        except:
            days_left = 99

        if status == "Completed":
            edge_color = "#16A34A"  # Green
            tag_text = "Completed"
        elif days_left < 0:
            edge_color = "#DC2626"  # Red Overdue
            tag_text = "OVERDUE"
        elif days_left <= 3:
            edge_color = "#EA580C"  # Orange Warning
            tag_text = f"Due in {days_left}d"
        else:
            edge_color = "#D1D5DB"  # Grey Default
            tag_text = "Normal"

        # Material Design Cards
        card = tk.Frame(scrollable_frame, bg="white", bd=0, highlightbackground="#E2E8F0", highlightthickness=1)
        card.pack(fill="x", pady=8, padx=5)

        # Color bar indicator block on left side edge
        left_indicator = tk.Frame(card, bg=edge_color, width=6)
        left_indicator.pack(side="left", fill="y")

        info_frame = tk.Frame(card, bg="white", padx=15, pady=12)
        info_frame.pack(side="left", fill="both", expand=True)

        tk.Label(info_frame, text=f"{task[1]} [{task[2]}]", font=("Arial", 13, "bold"), bg="white", fg="#0F172A").pack(
            anchor="w")

        sub_text = f"📅 Due Date: {task[4]}  |  ⭐ Priority: {task[3]}  |  🔔 Alert: {task[5]}"
        tk.Label(info_frame, text=sub_text, font=("Arial", 9), bg="white", fg="#64748B").pack(anchor="w", pady=(3, 0))
        if task[6]:  # If notes box is not empty
            tk.Label(info_frame, text=f"📝 Details: {task[6]}", font=("Arial", 9, "italic"), bg="white",
                     fg="#475569").pack(anchor="w", pady=(4, 0))

        # Buttons side configuration block
        actions_frame = tk.Frame(card, bg="white", padx=10)
        actions_frame.pack(side="right", fill="y")

        def complete(tid=task[0]):
            cursor.execute("UPDATE tasks SET status='Completed' WHERE id=?", (tid,))
            conn.commit()
            show_view_page()

        def delete(tid=task[0]):
            if messagebox.askyesno("Confirm Delete", "Permanently remove this assignment record?"):
                cursor.execute("DELETE FROM tasks WHERE id=?", (tid,))
                conn.commit()
                show_view_page()

        if status == "Pending":
            tk.Button(actions_frame, text="✔ Done", bg="#16A34A", fg="white", font=("Arial", 9, "bold"), bd=0, padx=10,
                      pady=4, cursor="hand2", command=complete).pack(side="left", padx=4)
        else:
            tk.Label(actions_frame, text="✅ Saved", font=("Arial", 9, "bold"), bg="white", fg="#16A34A").pack(
                side="left", padx=8)

        tk.Button(actions_frame, text="❌ Delete", bg="#EF4444", fg="white", font=("Arial", 9, "bold"), bd=0, padx=10,
                  pady=4, cursor="hand2", command=delete).pack(side="left", padx=4)


# ================= NAVIGATION LINKS GENERATION =================
create_nav_btn("📊  Dashboard", show_dashboard)
create_nav_btn("➕  Add Assignment", show_add_task)
create_nav_btn("📂  View Tasks Log", show_view_page)

# ================= START APP AND LOOP =================
show_dashboard()  # Open dashboard initially at launch
root.mainloop()