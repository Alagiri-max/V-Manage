import tkinter as tk
from tkinter import messagebox, filedialog
import mysql.connector
import os
from fpdf import FPDF
from datetime import datetime

# Create the main window
window = tk.Tk()
window.title("Conduct Certificate Generator")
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
    character = character_text.get("1.0", tk.END).strip()

    if not roll_no:
        messagebox.showerror("Error", "Please enter Roll Number!")
        return
    
    if not character:
        messagebox.showerror("Error", "Please enter the student's character!")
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

        generate_certificate(student, character)

    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")

# Function to generate the Conduct Certificate as a PDF
def generate_certificate(student, character):
    global saved_certificate_path

    # Ask user where to save the certificate
    file_path = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("PDF files", "*.pdf")],
        title="Save Conduct Certificate"
    )

    if not file_path:
        messagebox.showwarning("Cancelled", "Certificate generation cancelled.")
        return

    pdf = FPDF()
    pdf.add_page()
    
    # Check if background image exists
    if not os.path.exists("CONDUCT TEMPLATE.png"):
        messagebox.showerror("Error", "Background image 'CONDUCT TEMPLATE.png' not found!")
        return

    # Add background image
    pdf.image("CONDUCT TEMPLATE.png", 0, 0, 210, 297)  # A4 Size (210x297 mm)

    # Set font
    pdf.set_font("Helvetica", "", 12)

    # Fetch student details
    student_name = f"Mr. {student['name'].upper()}, ({student['rollno']})"
    father_name = f"son of Mr. {student.get('fname', 'N/A')}."
    course = f"{student.get('course', 'N/A')} Degree course during the academic year {student.get('academic_year', 'N/A')}."
    conduct_character = f"During that Period his Conduct and Character were {character}."
    
    # Get current date
    issue_date = datetime.now().strftime("%d-%m-%Y")

    # Format the full certificate text
    certificate_text = (
        f"This is to certify that {student_name}, {father_name} "
        f"was a bonafide student of this college, who studied {course}\n"
        f"{conduct_character}"
    )

    # Add certificate text to PDF
    pdf.set_xy(20, 120)  # Position where text should start
    pdf.multi_cell(170, 8, certificate_text, align="J")  # Justified text

    # Add issue date
    pdf.set_xy(20, 260)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(170, 10, f"Date of Issue: {issue_date}", align="C")

    # Add Principal text aligned to the right
    pdf.set_xy(130, 200)
    pdf.cell(50, 10, "Principal", align="R")

    # Save the PDF
    pdf.output(file_path, "F")

    messagebox.showinfo("Success", f"Conduct Certificate saved successfully!\n\nLocation: {file_path}")

    saved_certificate_path = file_path

# Input field for Roll Number
input_frame = tk.Frame(window, bg="#DFF6FF")
input_frame.pack(pady=10)

tk.Label(input_frame, text="Roll Number:", font=("Arial", 12, "bold"), bg="#DFF6FF").grid(row=0, column=0, padx=5, pady=5, sticky="e")
rollno_entry = tk.Entry(input_frame, font=("Arial", 12))
rollno_entry.grid(row=0, column=1, padx=5, pady=5)

# Textbox for entering the student's character
character_frame = tk.Frame(window, bg="#DFF6FF")
character_frame.pack(pady=10)
tk.Label(character_frame, text="Character and Conduct:", font=("Arial", 12, "bold"), bg="#DFF6FF").pack()
character_text = tk.Text(character_frame, font=("Arial", 12), height=3, width=50)
character_text.pack()

# Buttons to Fetch and Print the Certificate
fetch_button = tk.Button(window, text="Generate Certificate", font=("Arial", 12, "bold"), bg="green", fg="white", command=fetch_student)
fetch_button.pack(pady=10)

# Run the application
window.mainloop()
