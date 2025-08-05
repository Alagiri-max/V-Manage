import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector


# Database Connection
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="tiger",
        database="vc"
    )

# Function to update an individual fee
def update_individual_fee():
    rollno = roll_entry.get().strip()
    fee_type = fee_type_var.get().strip()  # Ensure no spaces
    amount = amount_entry.get().strip()

    if not rollno or not fee_type or not amount:
        messagebox.showerror("Error", "Please fill all fields!")
        return

    try:
        amount = float(amount)  # Convert amount to float
        conn = connect_db()
        cursor = conn.cursor()

        # Correct query format
        query = f"UPDATE fee_details SET `{fee_type}` = %s WHERE rollno = %s"
        cursor.execute(query, (amount, rollno))
        conn.commit()

        if cursor.rowcount > 0:
            messagebox.showinfo("Success", "Fee updated successfully!")
        else:
            messagebox.showwarning("Warning", "Roll number not found!")

        conn.close()
    except ValueError:
        messagebox.showerror("Error", "Invalid amount entered!")
    except Exception as e:
        messagebox.showerror("Error", str(e))


# Function to update fees by year
def update_fees_by_year():
    year = year_entry.get().strip()
    fee_type = fee_type_var.get()
    amount = amount_entry.get().strip()

    if not year or not fee_type or not amount:
        messagebox.showerror("Error", "Please fill all fields!")
        return

    try:
        amount = float(amount)
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("SELECT rollno FROM finalyear WHERE year = %s", (year,))
        rollnos = cursor.fetchall()

        if not rollnos:
            messagebox.showwarning("Warning", "No students found for the selected year!")
            return

        query = f"UPDATE fee_details SET {fee_type} = {amount} WHERE rollno IN (SELECT rollno FROM finalyear WHERE year = %s)"
        cursor.execute(query, (year,))
        conn.commit()

        messagebox.showinfo("Success", "Fees updated for all students in year " + year)
        conn.close()
    except Exception as e:
        messagebox.showerror("Error", str(e))

# Function to fetch individual fee details
def fetch_individual_fee():
    rollno = search_roll_entry.get().strip()
    if not rollno:
        messagebox.showerror("Error", "Please enter Roll Number!")
        return

    try:
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM fee_details WHERE rollno = %s", (rollno,))
        result = cursor.fetchone()
        conn.close()

        if result:
            fee_table.delete(*fee_table.get_children())
            fee_table.insert("", "end", values=result)
        else:
            messagebox.showwarning("Warning", "Roll Number not found!")
    except Exception as e:
        messagebox.showerror("Error", str(e))

# Function to fetch fee details by year
def fetch_fees_by_year():
    year = search_year_entry.get().strip()
    if not year:
        messagebox.showerror("Error", "Please enter Year!")
        return

    try:
        conn = connect_db()
        cursor = conn.cursor()

        query = """SELECT f.* FROM fee_details f 
                   JOIN finalyear y ON f.rollno = y.rollno 
                   WHERE y.year = %s"""
        cursor.execute(query, (year,))
        results = cursor.fetchall()
        conn.close()

        if results:
            fee_table.delete(*fee_table.get_children())
            for row in results:
                fee_table.insert("", "end", values=row)
        else:
            messagebox.showwarning("Warning", "No records found for year " + year)
    except Exception as e:
        messagebox.showerror("Error", str(e))

# GUI Window
root = tk.Tk()
root.title("Fee Management System")
root.state("zoomed")
root.configure(bg="#d9f2e6") 

# UI Frame for better organization
frame = tk.Frame(root, padx=20, pady=10, bg="#f4f4f4")
frame.pack(pady=10)

# Scrollable Table Frame
table_frame = tk.Frame(root)
table_frame.pack(pady=10, fill="both", expand=True)

# Scrollbars
y_scrollbar = ttk.Scrollbar(table_frame, orient="vertical")
x_scrollbar = ttk.Scrollbar(table_frame, orient="horizontal")

# Heading Label
tk.Label(frame, text="V-MANAGE Fee Management System", font=("Arial", 16, "bold"), bg="#f4f4f4", fg="blue").grid(row=0, columnspan=4, pady=10)

# Entry Fields
tk.Label(frame, text="Roll No:", bg="#f4f4f4").grid(row=1, column=0, sticky="w", padx=5, pady=5)
roll_entry = tk.Entry(frame, width=20)
roll_entry.grid(row=1, column=1, padx=5, pady=5)

tk.Label(frame, text="Fee Type:", bg="#f4f4f4").grid(row=1, column=2, sticky="w", padx=5, pady=5)
fee_type_var = tk.StringVar()
fee_type_dropdown = ttk.Combobox(frame, textvariable=fee_type_var, values=[
    "registration_fee", "admission_fee", "certificate_verification_fee", 
    "lab_major", "lab_wheel", "games", "association", "college_day",
    "students_aid", "stationery", "calendar", "magazine", "angle_research",
    "medical_inspection", "student_service", "world_university", "amenity",
    "nss", "flag_day", "red_cross", "convocation", "mess_fee", 
    "special_fee", "tuition_fee"
])
fee_type_dropdown.grid(row=1, column=3, padx=5, pady=5)

tk.Label(frame, text="Amount:", bg="#f4f4f4").grid(row=2, column=0, sticky="w", padx=5, pady=5)
amount_entry = tk.Entry(frame, width=20)
amount_entry.grid(row=2, column=1, padx=5, pady=5)

tk.Button(frame, text="Update Individual Fee", command=update_individual_fee, bg="green", fg="white").grid(row=2, column=3, padx=5, pady=5)

# Update Fees by Year
tk.Label(frame, text="Year:", bg="#f4f4f4").grid(row=3, column=0, sticky="w", padx=5, pady=5)
year_entry = tk.Entry(frame, width=20)
year_entry.grid(row=3, column=1, padx=5, pady=5)

tk.Button(frame, text="Update Fee by Year", command=update_fees_by_year, bg="blue", fg="white").grid(row=3, column=3, padx=5, pady=5)

# Search Fields
tk.Label(frame, text="Search Roll No:", bg="#f4f4f4").grid(row=4, column=0, sticky="w", padx=5, pady=5)
search_roll_entry = tk.Entry(frame, width=20)
search_roll_entry.grid(row=4, column=1, padx=5, pady=5)

tk.Button(frame, text="Fetch Individual Fee", command=fetch_individual_fee, bg="orange", fg="white").grid(row=4, column=3, padx=5, pady=5)

tk.Label(frame, text="Search Year:", bg="#f4f4f4").grid(row=5, column=0, sticky="w", padx=5, pady=5)
search_year_entry = tk.Entry(frame, width=20)
search_year_entry.grid(row=5, column=1, padx=5, pady=5)

tk.Button(frame, text="Fetch Fee by Year", command=fetch_fees_by_year, bg="purple", fg="white").grid(row=5, column=3, padx=5, pady=5)

# Table (Treeview)
columns = ["Roll No", "Year", "Registration Fee", "Admission Fee", "Cert. Verification", "Lab Major", "Lab Wheel", "Games", 
           "Association", "College Day", "Students Aid", "Stationery", "Calendar", "Magazine", "Angle Research",
           "Medical Inspection", "Student Service", "World University", "Amenity", "NSS", "Flag Day", "Red Cross", "Convocation","total Fee"]

fee_table = ttk.Treeview(table_frame, columns=columns, show="headings", height=8, 
                         yscrollcommand=y_scrollbar.set, xscrollcommand=x_scrollbar.set)

# Configure Scrollbars
y_scrollbar.config(command=fee_table.yview)
x_scrollbar.config(command=fee_table.xview)

# Pack Scrollbars
y_scrollbar.pack(side="right", fill="y")
x_scrollbar.pack(side="bottom", fill="x")

# Configure Columns
for col in columns:
    fee_table.heading(col, text=col)
    fee_table.column(col, width=120)

# Pack Table
fee_table.pack(fill="both", expand=True)

# Function to enable Mouse Wheel Scrolling
def on_mouse_wheel(event):
    fee_table.yview_scroll(-1 * (event.delta // 120), "units")  # Windows/Linux

def on_shift_mouse_wheel(event):
    fee_table.xview_scroll(-1 * (event.delta // 120), "units")  # macOS

# Bind Mouse Wheel to Table
fee_table.bind("<MouseWheel>", on_mouse_wheel)  # Windows/Linux
fee_table.bind("<Shift-MouseWheel>", on_shift_mouse_wheel)  # macOS

# Run Application
root.mainloop()
