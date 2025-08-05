import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from decimal import Decimal

# Database Connection
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="tiger",
        database="vc"
    )

# Function to fetch total fee
def fetch_total_fee():
    rollno = roll_entry.get().strip()
    if not rollno:
        messagebox.showerror("Error", "Please enter a Roll No!")
        return
    
    try:
        conn = connect_db()
        cursor = conn.cursor()
        query = "SELECT total_fee FROM fee_details WHERE rollno = %s"
        cursor.execute(query, (rollno,))
        result = cursor.fetchone()
        conn.close()

        if not result:
            messagebox.showwarning("Warning", "Roll number not found!")
            total_fee_label.config(text="Total Fee: Not Found", fg="red")
            return

        total_fee = float(result[0]) if isinstance(result[0], Decimal) else result[0]
        total_fee_label.config(text=f"Total Fee: ₹{total_fee}", fg="#154360")

    except Exception as e:
        messagebox.showerror("Error", str(e))

# Function to pay the fee
def pay_fee():
    rollno = roll_entry.get().strip()
    fee_type = fee_type_var.get().strip()
    amount = amount_entry.get().strip()

    if not rollno or not fee_type or not amount:
        messagebox.showerror("Error", "Please fill all fields!")
        return

    try:
        amount = float(amount)
        conn = connect_db()
        cursor = conn.cursor()
        query = f"SELECT {fee_type} FROM fee_details WHERE rollno = %s"
        cursor.execute(query, (rollno,))
        result = cursor.fetchone()

        if not result:
            messagebox.showwarning("Warning", "Roll number not found!")
            conn.close()
            return

        current_fee = result[0]
        if isinstance(current_fee, Decimal):
            current_fee = float(current_fee)

        if amount > current_fee:
            messagebox.showerror("Error", "Paid amount exceeds the due amount!")
            conn.close()
            return

        new_fee = current_fee - amount
        update_query = f"UPDATE fee_details SET {fee_type} = %s WHERE rollno = %s"
        cursor.execute(update_query, (new_fee, rollno))
        conn.commit()

        messagebox.showinfo("Success", f"Fee paid successfully!\nRemaining {fee_type}: ₹{new_fee}")

        # Clear all input fields after successful payment
        roll_entry.delete(0, tk.END)  # Clear Roll No field
        fee_type_var.set("")  # Reset Fee Type dropdown
        amount_entry.delete(0, tk.END)  # Clear Amount field
        total_fee_label.config(text="Total Fee: ₹0", fg="black")  # Reset Total Fee Label

        conn.close()

    except ValueError:
        messagebox.showerror("Error", "Invalid amount entered!")
    except Exception as e:
        messagebox.showerror("Error", str(e))


# GUI Window
root = tk.Tk()
root.title("Fee Payment System")
root.state("zoomed")
root.configure(bg="#EAF2F8")  # Light blue-gray background

# Main Frame with Border
main_frame = tk.Frame(root, bg="white", padx=30, pady=30, relief="ridge", bd=2)
main_frame.place(relx=0.5, rely=0.5, anchor="center")

# 🔹 Header Label
header_label = tk.Label(main_frame, text="V-MANAGE Fee Payment System", font=("Arial", 18, "bold"), fg="#154360", bg="white")
header_label.grid(row=0, column=0, columnspan=3, pady=10)

# 🔹 Roll No Entry
tk.Label(main_frame, text="Roll No:", bg="white", font=("Arial", 12, "bold"), fg="#2C3E50").grid(row=1, column=0, padx=10, pady=10, sticky="e")
roll_entry = tk.Entry(main_frame, font=("Arial", 12), width=25, relief="solid", bd=1)
roll_entry.grid(row=1, column=1, padx=10, pady=10, sticky="w")

fetch_button = tk.Button(main_frame, text="Show Total Fee", command=fetch_total_fee, bg="#007BFF", fg="white", font=("Arial", 11, "bold"), width=15, relief="flat")
fetch_button.grid(row=1, column=2, padx=10, pady=10)

# 🔹 Total Fee Display
total_fee_label = tk.Label(main_frame, text="Total Fee: ₹0", bg="white", fg="#154360", font=("Arial", 13, "bold"))
total_fee_label.grid(row=2, column=0, columnspan=3, pady=10)

# 🔹 Fee Type Dropdown
tk.Label(main_frame, text="Fee Type:", bg="white", font=("Arial", 12, "bold"), fg="#2C3E50").grid(row=3, column=0, padx=10, pady=10, sticky="e")
fee_type_var = tk.StringVar()
fee_type_dropdown = ttk.Combobox(main_frame, textvariable=fee_type_var, font=("Arial", 12), width=27, values=[
    "registration_fee", "admission_fee", "certificate_verification_fee", "lab_major", "lab_wheel", 
    "games", "association", "college_day", "students_aid", "stationery", "calendar", "magazine", 
    "angle_research", "medical_inspection", "student_service", "world_university", "amenity", 
    "nss", "flag_day", "red_cross", "convocation", "mess_fee", "special_fee", "tuition_fee"
])
fee_type_dropdown.grid(row=3, column=1, padx=10, pady=10, sticky="w")

# 🔹 Amount Entry
tk.Label(main_frame, text="Amount:", bg="white", font=("Arial", 12, "bold"), fg="#2C3E50").grid(row=4, column=0, padx=10, pady=10, sticky="e")
amount_entry = tk.Entry(main_frame, font=("Arial", 12), width=25, relief="solid", bd=1)
amount_entry.grid(row=4, column=1, padx=10, pady=10, sticky="w")

# 🔹 Pay Button
pay_button = tk.Button(main_frame, text="Pay Fee", command=pay_fee, bg="#28A745", fg="white", font=("Arial", 12, "bold"), width=20, relief="flat")
pay_button.grid(row=5, column=0, columnspan=3, pady=20)


root.mainloop()
