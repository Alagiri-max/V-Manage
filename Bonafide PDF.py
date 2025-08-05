import tkinter as tk
from tkinter import messagebox, filedialog
import mysql.connector
import os
from fpdf import FPDF
from datetime import datetime

# Create the main window
window = tk.Tk()
window.title("Bonafide Certificate Generator")
window.state("zoomed")
window.configure(bg="#D6EAF8")

# Global variable to store the generated certificate path
saved_certificate_path = None

# Function to connect to MySQL database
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

# Function to fetch student details from the database
def fetch_student():
    roll_no = rollno_entry.get().strip()

    if not roll_no:
        messagebox.showerror("Error", "Please enter the Roll Number!")
        return

    conn = connect_db()
    if not conn:
        return

    try:
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM finalyear WHERE rollno=%s"
        cursor.execute(query, (roll_no,))
        student = cursor.fetchone()
        conn.close()

        if not student:
            messagebox.showwarning("Not Found", "No student found with the given Roll Number.")
            return

        # Get the reason for the Bonafide Certificate
        reason = reason_text.get("1.0", tk.END).strip()
        if not reason:
            messagebox.showerror("Error", "Please enter the reason for the Bonafide Certificate!")
            return

        generate_certificate(student, reason)

    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")

# Function to generate the Bonafide Certificate as a PDF
def generate_certificate(student, reason):
    global saved_certificate_path

    file_path = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("PDF files", "*.pdf")],
        title="Save Bonafide Certificate"
    )

    if not file_path:
        messagebox.showwarning("Cancelled", "Certificate generation cancelled.")
        return

    pdf = FPDF()
    pdf.add_page()
    
    if not os.path.exists("123.png"):
        messagebox.showerror("Error", "Background image '123.png' not found!")
        return

    pdf.image("123.png", 0, 0, 210, 297)
    pdf.set_font("Helvetica", "", 12)

    student_name = f"Mr. {student['name'].upper()}, (Roll No: {student['rollno']})"
    father_name = f"Son of Thiru {student.get('fname', 'N/A')}"
    address = f"{student.get('p_address', 'N/A')}, {student.get('district', 'N/A')} - {student.get('pincode', 'N/A')}"
    course = f"{student.get('course', 'N/A')} Degree course during the academic year {student.get('academic_year', 'N/A')}"
    issue_date = datetime.now().strftime("%d-%m-%Y")

    certificate_text = (
        f"This is to certify that {student_name},"
        f"{father_name}, {address},"
        f"was a regular student of this college who studied {course}.\n\n"
        f"This certificate is issued for the purpose of {reason}."
    )

    pdf.set_xy(20, 120)
    pdf.multi_cell(170, 8, certificate_text, align="J")

    pdf.set_xy(130, 200)
    pdf.cell(50, 10, "Principal", align="R")
    pdf.set_xy(20, 260)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(170, 10, f"Date of Issue: {issue_date}", align="C")

    pdf.output(file_path, "F")
    messagebox.showinfo("Success", f"Bonafide Certificate saved successfully!\n\nLocation: {file_path}")
    saved_certificate_path = file_path

# Input fields for Roll Number
input_frame = tk.Frame(window, bg="#DFF6FF")
input_frame.pack(pady=10)

tk.Label(input_frame, text="Roll Number:", font=("Arial", 12, "bold"), bg="#DFF6FF").grid(row=0, column=0, padx=5, pady=5, sticky="e")
rollno_entry = tk.Entry(input_frame, font=("Arial", 12))
rollno_entry.grid(row=0, column=1, padx=5, pady=5)

# Textbox for entering the reason for the Bonafide Certificate
reason_frame = tk.Frame(window, bg="#DFF6FF")
reason_frame.pack(pady=10)
tk.Label(reason_frame, text="Reason for Bonafide:", font=("Arial", 12, "bold"), bg="#DFF6FF").pack()
reason_text = tk.Text(reason_frame, font=("Arial", 12), height=3, width=50)
reason_text.pack()

# Button to Fetch and Generate the Certificate
fetch_button = tk.Button(window, text="Generate Certificate", font=("Arial", 12, "bold"), bg="green", fg="white", command=fetch_student)
fetch_button.pack(pady=10)

# Run the application
window.mainloop()
