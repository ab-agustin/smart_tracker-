import tkinter as tk
from tkinter import ttk, messagebox

try:
    from tkcalendar import Calendar
except ImportError:
    Calendar = None  # Fallback kung wala pang tkcalendar sa system

# ================= MAIN WINDOW =================
root = tk.Tk()
root.title("Smart Assignment Tracker (Front-End Prototype)")
root.geometry("1050x650")
root.resizable(False, False)
root.configure(bg="#F4F6F9")

# ================= SIDEBAR PANEL =================
sidebar = tk.Frame(root, bg="#0F172A", width=220)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

# App Logo / Title Icon
tk.Label(sidebar, text="📚 SMART\nTRACKER", bg="#0F172A", fg="white",
         font=("Arial", 16, "bold"), justify="center").pack(pady=(30, 40))


# Modern Navigation Buttons Styling
def create_nav_btn(text, cmd):
    btn = tk.Button(sidebar, text=text, bg="#0F172A", fg="#94A3B8", font=("Arial", 11, "bold"),
                    bd=0, activebackground="#1E293B", activeforeground="white",
                    cursor="hand2", anchor="w", padx=20, pady=10, command=cmd)
    btn.pack(fill="x", padx=10, pady=2)

    # Hover Effects
    btn.bind("<Enter>", lambda e: btn.config(bg="#1E293B", fg="white"))
    btn.bind("<Leave>", lambda e: btn.config(bg="#0F172A", fg="#94A3B8"))
    return btn


# ================= MAIN CONTENT WINDOW =================
content = tk.Frame(root, bg="#F8FAFC")
content.pack(side="right", fill="both", expand=True)


def clear_content():
    for widget in content.winfo_children():
        widget.destroy()


# ================= PAGE 1: DASHBOARD VIEW =================
def show_dashboard():
    clear_content()

    # Header Frame
    header_frame = tk.Frame(content, bg="#F8FAFC")
    header_frame.pack(fill="x", padx=30, pady=(20, 10))

    tk.Label(header_frame, text="Smart Assignment Tracker", font=("Arial", 22, "bold"),
             bg="#F8FAFC", fg="#0F172A").pack(anchor="w")
    tk.Label(header_frame, text="Manage your assignments efficiently.", font=("Arial", 11),
             bg="#F8FAFC", fg="#64748B").pack(anchor="w", pady=(2, 10))

    # --- METRIC CARDS LAYOUT ---
    cards_frame = tk.Frame(content, bg="#F8FAFC")
    cards_frame.pack(fill="x", padx=30, pady=10)

    def make_card(parent, title, value, color, col_idx):
        card = tk.Frame(parent, bg="white", bd=0, highlightbackground="#E2E8F0", highlightthickness=1)
        card.grid(row=0, column=col_idx, padx=10, pady=5, sticky="nsew")
        parent.grid_columnconfigure(col_idx, weight=1)

        pad = tk.Frame(card, bg="white", padx=25, pady=20)
        pad.pack(fill="both", expand=True)

        lbl_val = tk.Label(pad, text=str(value), font=("Arial", 24, "bold"), fg="#0F172A", bg="white")
        lbl_val.pack(side="right", padx=10)

        lbl_title = tk.Label(pad, text=title, font=("Arial", 12, "bold"), fg=color, bg="white")
        lbl_title.pack(side="left", anchor="w")

    # MOCK DATA PRESENTATION FOR THE FRONT-END VIEW
    make_card(cards_frame, "📋 Pending", "3", "#2563EB", 0)
    make_card(cards_frame, "✅ Completed", "5", "#16A34A", 1)
    make_card(cards_frame, "⚠️ Overdue", "1", "#DC2626", 2)

    # --- CALENDAR CONTAINER LAYOUT ---
    calendar_section = tk.Frame(content, bg="white", bd=0, highlightbackground="#E2E8F0", highlightthickness=1)
    calendar_section.pack(fill="both", expand=True, padx=40, pady=(20, 30))

    cal_title = tk.Frame(calendar_section, bg="white", padx=15, pady=10)
    cal_title.pack(fill="x")
    tk.Label(cal_title, text="📅 Calendar Schedule", font=("Arial", 12, "bold"), bg="white", fg="#0F172A").pack(
        side="left")

    if Calendar:
        cal = Calendar(calendar_section, selectmode='day',
                       background='#0F172A', foreground='white',
                       headersbackground='#F1F5F9', headersforeground='#0F172A',
                       selectbackground='#2563EB', normalbackground='white', font="Arial 10")
        cal.pack(fill="both", expand=True, padx=15, pady=(0, 15))
    else:
        fallback_frame = tk.Frame(calendar_section, bg="#F8FAFC", pady=40)
        fallback_frame.pack(fill="both", expand=True)
        tk.Label(fallback_frame, text="(Calendar Component Space Holder - Install tkcalendar to render view)",
                 font=("Arial", 10, "italic"), fg="#64748B", bg="#F8FAFC").pack()


# ================= PAGE 2: ADD TASK FORM VIEW =================
def show_add_task():
    clear_content()

    tk.Label(content, text="➕ Add New Assignment", font=("Arial", 20, "bold"),
             bg="#F4F6F9", fg="#0F172A").pack(anchor="w", padx=40, pady=(30, 5))
    tk.Label(content, text="Fill out the project fields down below.", font=("Arial", 10),
             bg="#F4F6F9", fg="#64748B").pack(anchor="w", padx=40, pady=(0, 15))

    form = tk.Frame(content, bg="white", padx=30, pady=30, bd=0, highlightbackground="#E2E8F0", highlightthickness=1)
    form.pack(fill="x", padx=40, pady=10)

    # Form layout grid rows helper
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
    entry_deadline.insert(0, "2026-07-15")

    reminder_var = tk.StringVar(value="1 Day Before")
    r_combo = ttk.Combobox(form, textvariable=reminder_var,
                           values=["None", "1 Day Before", "2 Days Before", "1 Week Before"], state="readonly",
                           width=43)
    r_combo.grid(row=4, column=1, sticky="w", pady=8)
    create_form_row("Reminder Period", 4, r_combo)

    notes_box = tk.Text(form, width=45, height=4, font=("Arial", 10), bd=1, relief="solid")
    notes_box.grid(row=5, column=1, sticky="w", pady=8)
    create_form_row("Additional Notes", 5, notes_box)

    # Mock Button Action Trigger
    def mock_save():
        messagebox.showinfo("Front-End Prototype", "Mock Trigger: Form inputs validated. Ready to send to Backend DB!")
        show_dashboard()

    tk.Button(content, text="💾 Save Assignment", bg="#2563EB", fg="white", font=("Arial", 11, "bold"),
              padx=20, pady=8, bd=0, cursor="hand2", command=mock_save).pack(pady=20, padx=40, anchor="e")


# ================= PAGE 3: VIEW TASKS LIST VIEW =================
def show_view_page():
    clear_content()

    tk.Label(content, text="📂 Active Task Notebook", font=("Arial", 20, "bold"),
             bg="#F4F6F9", fg="#0F172A").pack(anchor="w", padx=40, pady=(30, 20))

    canvas = tk.Canvas(content, bg="#F4F6F9", borderwidth=0, highlightthickness=0)
    scrollbar = ttk.Scrollbar(content, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas, bg="#F4F6F9")

    scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw", width=750)
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True, padx=(40, 10))
    scrollbar.pack(side="right", fill="y")

    # MOCK DATA FOR VISUAL PRESENTATION OF CARDS & COLOR INDICATORS
    mock_list_tasks = [
        {"title": "Thesis Outline Submission", "course": "CS 301", "due": "2026-06-20", "pri": "High",
         "rem": "1 Day Before", "status": "Pending", "color": "#DC2626"},  # Red Edge
        {"title": "Math Problem Set 4", "course": "MATH 21", "due": "2026-06-28", "pri": "Medium",
         "rem": "2 Days Before", "status": "Pending", "color": "#EA580C"},  # Orange Edge
        {"title": "Physics Lab Report Draft", "course": "PHYS 11", "due": "2026-07-15", "pri": "Low",
         "rem": "1 Week Before", "status": "Completed", "color": "#16A34A"}  # Green Edge
    ]

    for task in mock_list_tasks:
        card = tk.Frame(scrollable_frame, bg="white", bd=0, highlightbackground="#E2E8F0", highlightthickness=1)
        card.pack(fill="x", pady=8, padx=5)

        # Color indicator edge bar block on the left
        left_indicator = tk.Frame(card, bg=task["color"], width=6)
        left_indicator.pack(side="left", fill="y")

        info_frame = tk.Frame(card, bg="white", padx=15, pady=12)
        info_frame.pack(side="left", fill="both", expand=True)

        tk.Label(info_frame, text=f"{task['title']} [{task['course']}]", font=("Arial", 13, "bold"), bg="white",
                 fg="#0F172A").pack(anchor="w")
        sub_text = f"📅 Due Date: {task['due']}  |  ⭐ Priority: {task['pri']}  |  🔔 Alert: {task['rem']}"
        tk.Label(info_frame, text=sub_text, font=("Arial", 9), bg="white", fg="#64748B").pack(anchor="w", pady=(3, 0))

        # Buttons Right Container Panel
        actions_frame = tk.Frame(card, bg="white", padx=10)
        actions_frame.pack(side="right", fill="y")

        def mock_action(action):
            messagebox.showinfo("Front-End Prototype", f"Mock Trigger: Action '{action}' clicked on card item!")

        if task["status"] == "Pending":
            tk.Button(actions_frame, text="✔ Done", bg="#16A34A", fg="white", font=("Arial", 9, "bold"), bd=0, padx=10,
                      pady=4, cursor="hand2", command=lambda: mock_action("Complete")).pack(side="left", padx=4)
        else:
            tk.Label(actions_frame, text="✅ Saved", font=("Arial", 9, "bold"), bg="white", fg="#16A34A").pack(
                side="left", padx=8)

        tk.Button(actions_frame, text="❌ Delete", bg="#EF4444", fg="white", font=("Arial", 9, "bold"), bd=0, padx=10,
                  pady=4, cursor="hand2", command=lambda: mock_action("Delete")).pack(side="left", padx=4)


# ================= ATTACH SIDEBAR NAV LINKS =================
create_nav_btn("📊  Dashboard", show_dashboard)
create_nav_btn("➕  Add Assignment", show_add_task)
create_nav_btn("📂  View Tasks Log", show_view_page)

# ================= RUN INTERFACE WINDOW =================
show_dashboard()  # Launch with Dashboard active
root.mainloop()