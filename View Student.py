import tkinter as tk
from tkinter import messagebox
import mysql.connector

# Create the main window
window = tk.Tk()
window.title("View Student Information")
window.state("zoomed")  # Full-screen mode
window.configure(bg="#DFF6FF")  # Matching background color

# Database Connection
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
    rollno = rollno_entry.get().strip()
    app_no = appno_entry.get().strip()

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

        # Populate labels with fetched data
        for column, value in student.items():
            label_text = field_mapping.get(column, column)
            if label_text in entries:
                entries[label_text].config(text=str(value) if value is not None else "N/A")

    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")

# Field mapping
field_mapping = {
    "rollno": "Roll Number", "app_no": "Application Number", "ad_num": "Admission Number",
    "ad_date": "Date of Admission", "emis": "EMIS ID", "salutation": "Salutation",
    "name": "Student Name", "name_aadhar": "Aadhar Name", "DOB": "DOB", "gender": "Gender",
    "blood": "Blood Group", "nationality": "Nationality", "religion": "Religion",
    "community": "Community", "caste": "Caste", "aadhar_num": "Aadhar Number",
    "graduate": "Graduate", "special": "Special", "abled": "Abled", "country": "Country",
    "state": "State", "loc_type": "Location Type", "district": "District", "taluk": "Taluk",
    "village": "Village", "block": "Block", "village_panchayat": "Village Panchayat",
    "pincode": "Pincode", "p_address": "Postal Address", "fname": "Father's Name",
    "mname": "Mother's Name", "foccup": "Father's Occupation", "moccup": "Mother's Occupation",
    "gname": "Guardian Name", "orphan": "Orphan", "income": "Annual Income",
    "par_contact": "Parent Contact", "account": "Bank Account Number", "ifsc": "IFSC Code",
    "bank": "Bank Name", "bankbranch": "Bank Branch", "bankcity": "Bank City",
    "accounttype": "Account Type", "streamtype": "Stream Type", "coursetype": "Course Type",
    "course": "Course", "branch": "Branch", "instruction": "Instruction Medium",
    "modeofstudy": "Mode of Study", "ad_type": "Admission Type", "lateral_entry": "Lateral Entry",
    "hosteller": "Hosteller", "joining_date": "Joining Date", "leaving_date": "Leaving Date",
    "current_status": "Current Status", "year": "Year", "hostel_type": "Hostel Type",
    "cc_num": "CC Number", "stu_mobile": "Student Mobile", "academic_year": "Academic Year",
    "date": "Date", "status": "Status", "batch": "Batch"
}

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

canvas.bind_all("<MouseWheel>", on_mouse_wheel)

# Title
tk.Label(scrollable_frame, text="VIEW STUDENT INFORMATION", font=("Arial", 16, "bold"), bg="#DFF6FF").grid(row=0, column=0, columnspan=6, pady=20)

# Input fields for Roll Number & Application Number
row_num = 1
tk.Label(scrollable_frame, text="Roll Number", font=("Arial", 12), bg="#DFF6FF").grid(row=row_num, column=0, padx=10, pady=5, sticky="e")
rollno_entry = tk.Entry(scrollable_frame, font=("Arial", 12))
rollno_entry.grid(row=row_num, column=1, padx=10, pady=5, sticky="w")

tk.Label(scrollable_frame, text="Application Number", font=("Arial", 12), bg="#DFF6FF").grid(row=row_num, column=2, padx=10, pady=5, sticky="e")
appno_entry = tk.Entry(scrollable_frame, font=("Arial", 12))
appno_entry.grid(row=row_num, column=3, padx=10, pady=5, sticky="w")

# Fetch button
fetch_btn = tk.Button(scrollable_frame, text="Fetch Student", font=("Arial", 12, "bold"), bg="blue", fg="white", width=15, command=fetch_student)
fetch_btn.grid(row=row_num, column=4, padx=10, pady=5)

row_num += 1

# Frame for displaying student details
entries = {}
labels_texts = list(field_mapping.values())

for i, label_text in enumerate(labels_texts):
    col_num = i % 3
    if col_num == 0 and i > 0:
        row_num += 1

    tk.Label(scrollable_frame, text=label_text + ":", font=("Arial", 12, "bold"), bg="#DFF6FF").grid(row=row_num, column=col_num * 2, padx=5, pady=3, sticky="e")

    value_label = tk.Label(scrollable_frame, text="N/A", font=("Arial", 12), relief="sunken", width=25, anchor="w", bg="white")
    value_label.grid(row=row_num, column=(col_num * 2) + 1, padx=5, pady=3, sticky="we")

    entries[label_text] = value_label

# Function to clear fields
def clear_fields():
    rollno_entry.delete(0, tk.END)
    appno_entry.delete(0, tk.END)
    for label in entries.values():
        label.config(text="N/A")

# Buttons for actions
button_frame = tk.Frame(scrollable_frame, bg="#DFF6FF")
button_frame.grid(row=row_num + 1, columnspan=6, pady=20)

tk.Button(button_frame, text="Clear Fields", font=("Arial", 12, "bold"), bg="red", fg="white", width=15, command=clear_fields).pack(side="left", padx=10)

# Run application
window.mainloop()
