import tkinter as tk
from tkinter import ttk
from tkcalendar import Calendar

# ================= MAIN WINDOW =================
app = tk.Tk()
app.title("Smart Assignment Deadline Tracker")
app.geometry("1050x650")
app.resizable(False, False)
app.configure(bg="white")

# ================= SIDEBAR PANEL =================
sidebar = tk.Frame(app, bg="maroon", width=220)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

# App Logo / Title Icon
tk.Label(sidebar, text="SMART\nASSIGNMENT\nDEADLINE\nTRACKER", bg="maroon", fg="white",font=("Times New Roman", 16, "bold"), justify="center").pack(pady=(30, 40))

# Modern Navigation Buttons Styling
def create_nav_btn(text, cmd):
    btn = tk.Button(sidebar, text=text, bg="white", fg="light gray", font=("Times New Roman", 11, "bold"),cursor="hand2", anchor="w", padx=20, pady=10, command=cmd)
    btn.pack(fill="x", padx=10, pady=2)

    # Hover Effects
    btn.bind("<Enter>", lambda e: btn.config(bg="white", fg="black"))
    btn.bind("<Leave>", lambda e: btn.config(bg="maroon", fg="light gray"))
    return btn


# ================= MAIN CONTENT WINDOW =================
content = tk.Frame(app, bg="white")
content.pack(side="right", fill="both", expand=True)


def clear_content():
    for widget in content.winfo_children():
        widget.destroy()


# ================= PAGE 1: DASHBOARD VIEW =================
def show_dashboard():
    clear_content()

    # Header Frame
    header_frame = tk.Frame(content, bg="white")
    header_frame.pack(fill="x", padx=30, pady=(20, 10))

    tk.Label(header_frame, text="Smart Assignment Deadline Tracker", font=("Times New Roman", 22, "bold"),bg="white", fg="maroon").pack(anchor="w")
    tk.Label(header_frame, text="Manage your assignments efficiently.", font=("Arial", 11, "italic"),bg="white", fg="black").pack(anchor="w", pady=(2, 10))

    # --- METRIC CARDS LAYOUT ---
    cards_frame = tk.Frame(content, bg="white")
    cards_frame.pack(fill="x", padx=30, pady=10)

    def make_card(parent, title, color, col_idx):
        card = tk.Frame(parent, bg="white", bd=0, highlightbackground="gray", highlightthickness=1)
        card.grid(row=0, column=col_idx, padx=10, pady=5, sticky="nsew")
        parent.grid_columnconfigure(col_idx, weight=1)

        pad = tk.Frame(card, bg="white", padx=25, pady=20)
        pad.pack(fill="both", expand=True)

        # Dashboard Counters (Variables/Dynamic values will be assigned here by Backend)
        label_val = tk.Label(pad, text="0", font=("Times New Roman", 24, "bold"), fg="black", bg="white")
        label_val.pack(side="right", padx=10)

        label_title = tk.Label(pad, text=title, font=("Times New Roman", 12, "bold"), fg=color, bg="white")
        label_title.pack(side="left", anchor="w")

    make_card(cards_frame, "Pending", "blue", 0)
    make_card(cards_frame, "Completed", "green", 1)
    make_card(cards_frame, "Overdue", "red", 2)

    # --- CALENDAR CONTAINER LAYOUT ---
    calendar_section = tk.Frame(content, bg="white", bd=0, highlightbackground="light gray", highlightthickness=1)
    calendar_section.pack(fill="both", expand=True, padx=40, pady=(20, 30))

    cal_title = tk.Frame(calendar_section, bg="white", padx=15, pady=10)
    cal_title.pack(fill="x")
    tk.Label(cal_title, text="Calendar Schedule", font=("Times New Roman", 12, "bold"), bg="white", fg="black").pack(side="left")

    if Calendar:
        cal = Calendar(calendar_section, selectmode='day',
                       bg='dark blue', fg='white',
                       headersbackground='light gray', headersforeground='black',
                       selectbackground='blue', normalbackground='white', font=("Times New Roman", 10))
        cal.pack(fill="both", expand=True, padx=15, pady=(0, 15))
    else:
        fallback_frame = tk.Frame(calendar_section, bg="gray blue", pady=40)
        fallback_frame.pack(fill="both", expand=True)
        tk.Label(fallback_frame, text="(Calendar Component Space Holder - Install tkcalendar to render view)",font=("Times New Roman", 10, "italic"), fg="slate", bg="gray blue").pack()


# ================= PAGE 2: ADD TASK FORM VIEW =================
def show_add_task():
    clear_content()

    tk.Label(content, text=" + Add New Assignment", font=("Times New Roman", 20, "bold"),bg="white", fg="maroon").pack(anchor="w", padx=40, pady=(30, 5))
    tk.Label(content, text="Fill out the required project fields down below.", font=("Times New Roman", 10, "italic"),bg="white", fg="black").pack(anchor="w", padx=40, pady=(0, 15))

    form = tk.Frame(content, bg="white", padx=30, pady=30, bd=0, highlightbackground="#E2E8F0", highlightthickness=1)
    form.pack(fill="x", padx=40, pady=10)

    # Form layout grid rows helper
    def create_form_row(label_text, row_idx, is_widget=None):
        tk.Label(form, text=label_text, font=("Times New Roman", 10, "bold"), bg="white", fg="#334155").grid(row=row_idx,column=0, sticky="w",pady=8, padx=(0, 20))

        if is_widget: return is_widget
        entry = tk.Entry(form, font=("Times New Roman", 10), width=45, bd=1, relief="solid", highlightthickness=0)
        entry.grid(row=row_idx, column=1, sticky="w", pady=8)
        return entry

    entry_title = create_form_row("Task Title *", 0)
    entry_subject = create_form_row("Subject / Course *", 1)
    entry_deadline = create_form_row("Deadline (YYYY-MM-DD) *", 3)

    reminder_var = tk.StringVar(value="1 Day Before")
    r_combo = ttk.Combobox(form, textvariable=reminder_var,values=["None", "1 Day Before", "2 Days Before", "1 Week Before"], state="readonly",width=43)
    r_combo.grid(row=4, column=1, sticky="w", pady=8)
    create_form_row("Reminder Period", 4, r_combo)

    notes_box = tk.Text(form, width=45, height=4, font=("Times New Roman", 10), bd=1, relief="solid")
    notes_box.grid(row=5, column=1, sticky="w", pady=8)
    create_form_row("Additional Notes (optional)", 5, notes_box)

    tk.Button(content, text="Save Assignment", bg="maroon", fg="white", font=("Times New Roman", 11, "bold"),padx=20, pady=8, bd=0, cursor="hand2").pack(pady=20, padx=40, anchor="e")


# ================= PAGE 3: VIEW TASKS LIST VIEW =================
def show_view_page():
    clear_content()

    tk.Label(content, text="My Task Notebook", font=("Times New Roman", 20, "bold"),bg="white", fg="maroon").pack(anchor="w", padx=40, pady=(30, 20))

    canvas = tk.Canvas(content, bg="white", borderwidth=0, highlightthickness=0)
    scrollbar = ttk.Scrollbar(content, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas, bg="white")

    scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw", width=750)
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True, padx=(40, 10))
    scrollbar.pack(side="right", fill="y")

    tk.Label(scrollable_frame, text="No active assignments loaded yet.", font=("Times New Roman", 14), bg="white",fg="maroon").pack(pady=40)

# ================= ATTACH SIDEBAR NAV LINKS =================
create_nav_btn("Dashboard", show_dashboard)
create_nav_btn("Add Assignment", show_add_task)
create_nav_btn("View Tasks Log", show_view_page)

# ================= RUN INTERFACE WINDOW =================
show_dashboard()  # Launch with Dashboard active
app.mainloop()