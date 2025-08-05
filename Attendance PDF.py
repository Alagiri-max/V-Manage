import tkinter as tk
from tkinter import messagebox
from tkinter.filedialog import asksaveasfilename
from fpdf import FPDF

# Function to generate attendance certificate
def generate_certificate():
    name = name_entry.get()
    roll_no = roll_no_entry.get()
    year = year_entry.get()
    major = major_entry.get()
    academic_year = academic_year_entry.get()
    working_days = working_days_entry.get()
    attended_days = attended_days_entry.get()

    if not all([name, roll_no, year, major, academic_year, working_days, attended_days]):
        messagebox.showerror("Input Error", "All fields are required!")
        return

    filepath = asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF files", "*.pdf")])
    if not filepath:
        return

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.set_left_margin(20)
    pdf.set_right_margin(20)

    # Title
    pdf.set_font("Arial", style='B', size=16)
    pdf.cell(0, 10, txt="ATTENDANCE CERTIFICATE", ln=True, align='C')
    pdf.ln(10)

    # Content
    pdf.set_font("Arial", size=12)
    content = (
        f"1. Name of the student                                 : {name}\n"
        f"2. Roll No                                             : {roll_no}\n"
        f"3. Year                                                : {year}\n"
        f"4. Major                                               : {major}\n"
        f"5. Year of Study                                       : {academic_year}\n"
        f"6. No. of working days during the year                 : {working_days} Days (2 Semesters)\n"
        f"7. No. of days the above student attended this college : {attended_days} Days"
    )

    for line in content.splitlines():
        pdf.multi_cell(0, 10, txt=line, align='J')

    pdf.output(filepath)
    messagebox.showinfo("Success", f"Certificate saved as {filepath}")

# Create main application window
root = tk.Tk()
root.title("Attendance Certificate Generator")

# Input Fields
fields_frame = tk.Frame(root)
fields_frame.pack(pady=10)

tk.Label(fields_frame, text="Name of the student").grid(row=0, column=0, padx=10, pady=5, sticky='w')
name_entry = tk.Entry(fields_frame, width=50)
name_entry.grid(row=0, column=1, padx=10, pady=5)

tk.Label(fields_frame, text="Roll No").grid(row=1, column=0, padx=10, pady=5, sticky='w')
roll_no_entry = tk.Entry(fields_frame, width=50)
roll_no_entry.grid(row=1, column=1, padx=10, pady=5)

tk.Label(fields_frame, text="Year").grid(row=2, column=0, padx=10, pady=5, sticky='w')
year_entry = tk.Entry(fields_frame, width=50)
year_entry.grid(row=2, column=1, padx=10, pady=5)

tk.Label(fields_frame, text="Major").grid(row=3, column=0, padx=10, pady=5, sticky='w')
major_entry = tk.Entry(fields_frame, width=50)
major_entry.grid(row=3, column=1, padx=10, pady=5)

tk.Label(fields_frame, text="Academic Year").grid(row=4, column=0, padx=10, pady=5, sticky='w')
academic_year_entry = tk.Entry(fields_frame, width=50)
academic_year_entry.grid(row=4, column=1, padx=10, pady=5)

tk.Label(fields_frame, text="No. of working days during the year").grid(row=5, column=0, padx=10, pady=5, sticky='w')
working_days_entry = tk.Entry(fields_frame, width=50)
working_days_entry.grid(row=5, column=1, padx=10, pady=5)

tk.Label(fields_frame, text="No. of days attended").grid(row=6, column=0, padx=10, pady=5, sticky='w')
attended_days_entry = tk.Entry(fields_frame, width=50)
attended_days_entry.grid(row=6, column=1, padx=10, pady=5)

# Generate Certificate Button
tk.Button(root, text="Generate Certificate", command=generate_certificate).pack(pady=20)

# Start the application
root.mainloop()
