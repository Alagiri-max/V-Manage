import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
import mysql.connector
from PIL import Image, ImageTk

# Create the main window
window = tk.Tk()
window.title("Student Information System")
window.state("zoomed")  # Automatically fills the window

# Set background color
bg_color = "#e6f7ff"
window.configure(bg=bg_color)

# Create a scrollable canvas
canvas = tk.Canvas(window, bg=bg_color)
scrollbar = tk.Scrollbar(window, orient="vertical", command=canvas.yview)
canvas.configure(yscrollcommand=scrollbar.set)

# Create a frame inside the canvas to hold form fields
frame = tk.Frame(canvas, bg=bg_color)
frame_window = canvas.create_window((0, 0), window=frame, anchor="nw")

# Pack canvas and scrollbar
canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# Function to update the scroll region
def configure_scroll(event):
    canvas.configure(scrollregion=canvas.bbox("all"))

def _on_mouse_wheel(event):
    if window.tk.call("tk", "windowingsystem") == "win32":
        canvas.yview_scroll(-1 * int(event.delta / 120), "units")
    else:
        canvas.yview_scroll(-1 * int(event.delta), "units")

# Bind scrolling events
frame.bind("<Configure>", configure_scroll)
canvas.bind_all("<MouseWheel>", _on_mouse_wheel)

# Add a heading to the form
title_label = tk.Label(frame, text="STUDENT INFORMATION FORM", font=("Arial", 18, "bold"), bg=bg_color, fg="black")
title_label.grid(row=0, column=0, columnspan=6, pady=20)  # Centering title

# Labels and Entry fields
labels_texts = [
    "Roll Number", "Application Number", "Admission Number", "Date of Admission", "EMIS ID", "Salutation",
    "Student Name", "Student Name (Aadhar)", "DOB", "Gender", "Blood Group", "Nationality", "Religion",
    "Community", "Caste", "Community Certificate Number", "Aadhar Number", "Graduate Status",
    "Special Category", "Differently Abled", "Student Mobile", "Country", "State", "Location Type",
    "District", "Taluk", "Village", "Block", "Village Panchayat", "Pincode", "Postal Address",
    "Father's Name", "Mother's Name", "Father's Occupation", "Mother's Occupation", "Guardian Name",
    "Orphan Status", "Annual Income", "Parent Contact", "Bank Account Number", "IFSC Code",
    "Bank Name", "Bank Branch", "Bank City", "Account Type", "Stream Type", "Course Type",
    "Course", "Branch", "Instruction Medium", "Mode of Study", "Admission Type",
    "Lateral Entry", "Hosteller", "Joining Date", "Leaving Date", "Hostel Type",
    "Current Status", "Year of Study", "Academic Year"
]

entries = {}  # Store entry widgets
columns = 3   # Number of columns

for i, label_text in enumerate(labels_texts):
    row, col = divmod(i, columns)  # Arrange labels in 3 columns

    label = tk.Label(frame, text=label_text, bg=bg_color, font=("Arial", 12))
    label.grid(row=row+1, column=col * 2, padx=10, pady=5, sticky="e")

    entry = tk.Entry(frame, font=("Arial", 12))
    entry.grid(row=row+1, column=(col * 2) + 1, padx=10, pady=5, sticky="w")

    entries[label_text] = entry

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

# Validate numeric fields
def is_valid_number(value, field_name):
    if value and not value.isdigit():
        messagebox.showerror("Invalid Input", f"{field_name} must be numeric!")
        return False
    return True

# Insert data into MySQL
def insert_data():
    rollno = entries["Roll Number"].get().strip()
    application_number = entries["Application Number"].get().strip()

    if not rollno and not application_number:
        messagebox.showerror("Error", "Either Roll Number or Application Number is required!")
        return

    # Validate numeric fields
    for field in ["Aadhar Number", "Student Mobile", "Pincode", "Parent Contact"]:
        if not is_valid_number(entries[field].get(), field):
            return

    confirm = messagebox.askyesno("Confirm Creation", "Are you sure you want to create this student record?")
    if not confirm:
        return

    conn = connect_db()
    if not conn:
        return
    
    try:
        cursor = conn.cursor()

        # Check for duplicate entry
        cursor.execute("SELECT COUNT(*) FROM finalyear WHERE rollno=%s OR app_no=%s", (rollno, application_number))
        if cursor.fetchone()[0] > 0:
            messagebox.showwarning("Duplicate Entry", "Student with this Roll Number or Application Number already exists!")
            conn.close()
            return

        query = """
        INSERT INTO finalyear (
            rollno, app_no, ad_num, ad_date, emis, salutation, name, name_aadhar, DOB, gender, blood, nationality, religion, community,
            caste, cc_num, aadhar_num, graduate, special, abled, stu_mobile, country, state, loc_type, district, taluk, village, block,
            village_panchayat, pincode, p_address, fname, mname, foccup, moccup, gname, orphan, income, par_contact, account, ifsc, bank,
            bankbranch, bankcity, accounttype, streamtype, coursetype, course, branch, instruction, modeofstudy, ad_type, lateral_entry,
            hosteller, joining_date, leaving_date, hostel_type, current_status, year, academic_year
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        values = tuple(entries[label].get().strip() or None for label in labels_texts)

        cursor.execute(query, values)
        conn.commit()
        messagebox.showinfo("Success", "Data inserted successfully!")

    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")
    
    finally:
        conn.close()

def clear_form():
    for entry in entries.values():
        entry.delete(0, tk.END)

# Buttons
button_frame = tk.Frame(frame, bg=bg_color)
button_frame.grid(row=len(labels_texts) // columns + 2, columnspan=columns * 2, pady=20)

tk.Button(button_frame, text="Submit", font=("Arial", 12, "bold"), bg="green", fg="white", width=15, command=insert_data).pack(side="left", padx=10)
tk.Button(button_frame, text="Clear", font=("Arial", 12, "bold"), bg="red", fg="white", width=15, command=clear_form).pack(side="left", padx=10)

# Run the Tkinter main loop
window.mainloop()
