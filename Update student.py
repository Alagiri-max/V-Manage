import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from tkcalendar import DateEntry

# Create the main window
window = tk.Tk()
window.title("Update Student Information")
window.state("zoomed")  # Full-screen window
window.configure(bg="#DFF6FF")  # Matching background color

# Database Connection Function
def connect_db():
    try:
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="tiger",
            database="vc"
        )
    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error connecting to MySQL: {err}")
        return None

# Function to fetch student details
def fetch_student():
    rollno = entries["Roll Number"].get().strip()
    app_no = entries["Application Number"].get().strip()

    if not rollno and not app_no:
        messagebox.showerror("Error", "Please enter either Roll Number or Application Number!")
        return

    conn = connect_db()
    if not conn:
        return

    try:
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM finalyear WHERE `rollno`=%s OR `app_no`=%s"
        cursor.execute(query, (rollno, app_no))
        student = cursor.fetchone()
        conn.close()

        if not student:
            messagebox.showwarning("Not Found", "No student found with the given details.")
            return

        for column, value in student.items():
            label_text = field_mapping.get(column, column)
            if label_text in entries:
                entries[label_text].delete(0, tk.END)
                entries[label_text].insert(0, str(value) if value is not None else "")
    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")

# Function to update student details in the database
def update_student():
    rollno = entries["Roll Number"].get().strip()
    
    if not rollno:
        messagebox.showerror("Error", "Roll Number is required for updating records!")
        return

    conn = connect_db()
    if not conn:
        return

    try:
        cursor = conn.cursor()

        # Create the update query dynamically for all fields
        update_fields = []
        values = []

        for db_column, label_text in field_mapping.items():
            field_value = entries[label_text].get().strip()
            update_fields.append(f"`{db_column}` = %s")
            values.append(field_value if field_value else None)

        values.append(rollno)  # Roll Number is used as the condition

        query = f"UPDATE finalyear SET {', '.join(update_fields)} WHERE rollno = %s"

        cursor.execute(query, values)
        conn.commit()

        if cursor.rowcount > 0:
            messagebox.showinfo("Success", "Student record updated successfully!")
        else:
            messagebox.showwarning("No Change", "No records updated. Please check the Roll Number.")

    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")

    finally:
        conn.close()

# Function to clear all fields
def clear_fields():
    for entry in entries.values():
        entry.delete(0, tk.END)

# Scrollable frame setup
main_frame = tk.Frame(window, bg="#DFF6FF")
main_frame.pack(fill="both", expand=True, padx=20, pady=20)

canvas = tk.Canvas(main_frame, bg="#DFF6FF")
scrollbar = tk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
scrollable_frame = tk.Frame(canvas, bg="#DFF6FF")

scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# Enable Mouse Wheel Scrolling
def on_mouse_wheel(event):
    canvas.yview_scroll(-1 * (event.delta // 120), "units")

window.bind("<MouseWheel>", on_mouse_wheel)

# Title
tk.Label(scrollable_frame, text="STUDENT INFORMATION UPDATE", font=("Arial", 16, "bold"), bg="#DFF6FF").grid(row=0, column=0, columnspan=6, pady=20)

entries = {}
row_num = 1

# Place Roll Number and Application Number first
for i, field in enumerate(["Roll Number", "Application Number"]):
    tk.Label(scrollable_frame, text=field, font=("Arial", 12), bg="#DFF6FF").grid(row=row_num, column=i * 2, padx=10, pady=5, sticky="e")
    entry = tk.Entry(scrollable_frame, font=("Arial", 12))
    entry.grid(row=row_num, column=(i * 2) + 1, padx=10, pady=5, sticky="w")
    entries[field] = entry

# Fetch button placed after Roll Number & Application Number
fetch_btn = tk.Button(scrollable_frame, text="Fetch Student", font=("Arial", 12, "bold"), bg="blue", fg="white", width=15, command=fetch_student)
fetch_btn.grid(row=row_num, column=4, padx=10, pady=5)

row_num += 1  # Move to the next row

# Field Mapping
field_mapping = {
    "ad_num": "Admission Number", "ad_date": "Date of Admission", "emis": "EMIS ID", "salutation": "Salutation",
    "name": "Student Name", "name_aadhar": "Name as per Aadhar", "DOB": "DOB", "gender": "Gender", "blood": "Blood Group",
    "nationality": "Nationality", "religion": "Religion", "community": "Community", "caste": "Caste", "cc_num": "CC Number",
    "aadhar_num": "Aadhar Number", "graduate": "Graduate", "special": "Special Category", "abled": "Differently Abled",
    "stu_mobile": "Student Mobile", "country": "Country", "state": "State", "loc_type": "Location Type", "district": "District",
    "taluk": "Taluk", "village": "Village", "block": "Block", "village_panchayat": "Village Panchayat", "pincode": "Pincode",
    "p_address": "Postal Address", "fname": "Father's Name", "mname": "Mother's Name", "foccup": "Father's Occupation",
    "moccup": "Mother's Occupation", "gname": "Guardian Name", "orphan": "Orphan Status", "income": "Annual Income",
    "par_contact": "Parent Contact", "account": "Bank Account Number", "ifsc": "IFSC Code", "bank": "Bank Name",
    "bankbranch": "Bank Branch", "bankcity": "Bank City", "accounttype": "Account Type", "streamtype": "Stream Type",
    "coursetype": "Course Type", "course": "Course", "branch": "Branch", "instruction": "Instruction Medium",
    "modeofstudy": "Mode of Study", "ad_type": "Admission Type", "lateral_entry": "Lateral Entry", "hosteller": "Hosteller",
    "joining_date": "Joining Date", "leaving_date": "Leaving Date", "hostel_type": "Hostel Type", "current_status": "Current Status",
    "year": "Year", "academic_year": "Academic Year"
}

# Creating input fields (3 columns layout)
labels_texts = list(field_mapping.values())
for i, label_text in enumerate(labels_texts):
    col_num = i % 3  # Spread across 3 columns
    if col_num == 0 and i > 0:
        row_num += 1  # Move to the next row

    tk.Label(scrollable_frame, text=label_text, font=("Arial", 12), bg="#DFF6FF").grid(row=row_num, column=col_num * 2, padx=10, pady=5, sticky="e")
    entry = tk.Entry(scrollable_frame, font=("Arial", 12))
    entry.grid(row=row_num, column=(col_num * 2) + 1, padx=10, pady=5, sticky="w")
    entries[label_text] = entry

# Buttons for actions
button_frame = tk.Frame(scrollable_frame, bg="#DFF6FF")
button_frame.grid(row=row_num + 1, columnspan=6, pady=20)

tk.Button(button_frame, text="Update Student", font=("Arial", 12, "bold"), bg="green", fg="white", width=15, command=update_student).pack(side="left", padx=10)
tk.Button(button_frame, text="Clear Fields", font=("Arial", 12, "bold"), bg="red", fg="white", width=15, command=clear_fields).pack(side="left", padx=10)

# Run application
window.mainloop()
