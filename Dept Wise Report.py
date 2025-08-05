import mysql.connector
import pandas as pd
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from openpyxl import load_workbook

# Database connection details
HOST = "localhost"
USER = "root"
PASSWORD = "tiger"
DATABASE = "vc"
TABLE_NAME = "finalyear"

class BranchDataApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Department Data Viewer & Exporter")
        self.root.state("zoomed")
        self.root.configure(bg="#d9f2e6")  # Light greenish background

        # Department Selection
        tk.Label(root, text="Department:", bg="#d9f2e6", font=("Arial", 12, "bold")).grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.branch_options = [
            "ECONOMICS", "HISTORY", "MATHEMATICS", "COMMERCE", "PHYSICS",
            "CHEMISTRY", "BOTANY", "ZOOLOGY", "COMPUTER SCIENCE", "COMPUTER APPLICATION"
        ]
        self.branch_combobox = ttk.Combobox(root, values=self.branch_options, state="readonly", font=("Arial", 12))
        self.branch_combobox.grid(row=0, column=1, padx=5, pady=5)
        self.branch_combobox.set("Select")

        # Fetch Button
        self.fetch_button = tk.Button(root, text="Fetch Data", command=self.fetch_data, bg="#2d98da", fg="white", font=("Arial", 12, "bold"), padx=10, pady=5)
        self.fetch_button.grid(row=0, column=2, padx=5, pady=5)

        # Frame for Table & Scrollbars
        frame = tk.Frame(root, bg="#d9f2e6")
        frame.grid(row=1, column=0, columnspan=3, padx=10, pady=10, sticky="nsew")

        # Scrollbars
        self.v_scrollbar = ttk.Scrollbar(frame, orient="vertical")
        self.h_scrollbar = ttk.Scrollbar(frame, orient="horizontal")

        # Treeview (Table)
        self.tree = ttk.Treeview(frame, show="headings", yscrollcommand=self.v_scrollbar.set, xscrollcommand=self.h_scrollbar.set)

        # Configure Scrollbars
        self.v_scrollbar.config(command=self.tree.yview)
        self.h_scrollbar.config(command=self.tree.xview)

        # Pack Treeview and Scrollbars
        self.v_scrollbar.pack(side="right", fill="y")
        self.h_scrollbar.pack(side="bottom", fill="x")
        self.tree.pack(expand=True, fill="both")

        # Export Button (Initially Disabled)
        self.export_button = tk.Button(root, text="Export to Excel", command=self.export_to_excel, state=tk.DISABLED, bg="#38ada9", fg="white", font=("Arial", 12, "bold"), padx=10, pady=5)
        self.export_button.grid(row=2, column=1, pady=10)

    def fetch_data(self):
        """Fetches data from MySQL based on selected department."""
        branch = self.branch_combobox.get()
        if branch == "Select":
            messagebox.showerror("Input Error", "Please select a department!")
            return

        try:
            # Connect to MySQL
            connection = mysql.connector.connect(host=HOST, user=USER, password=PASSWORD, database=DATABASE)
            cursor = connection.cursor()

            # Fetch Data Query
            query = "SELECT name, rollno, community, year, branch FROM finalyear WHERE branch = %s"
            cursor.execute(query, (branch,))
            results = cursor.fetchall()

            if results:
                # Convert to DataFrame
                self.df = pd.DataFrame(results, columns=["Name", "Roll No", "Community", "Year", "Department"])
                
                # Convert all DataFrame values to Uppercase
                self.df = self.df.applymap(lambda x: str(x).upper())

                # Add Serial Number (S.No)
                self.df.insert(0, "S.No", range(1, len(self.df) + 1))

                # Clear Previous Data
                self.tree.delete(*self.tree.get_children())

                # Set Columns
                self.tree["columns"] = list(self.df.columns)
                for col in self.df.columns:
                    self.tree.heading(col, text=col)
                    self.tree.column(col, anchor="center", width=120)

                # Insert Data in Uppercase
                for row in self.df.itertuples(index=False):
                    self.tree.insert("", "end", values=tuple(str(value).upper() for value in row))

                # Enable Export Button
                self.export_button["state"] = tk.NORMAL

            else:
                messagebox.showinfo("No Data", "No records found for the selected department.")

            # Close Connection
            cursor.close()
            connection.close()

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")

    def export_to_excel(self):
        """Exports displayed data to an Excel file."""
        if not hasattr(self, 'df') or self.df.empty:
            messagebox.showerror("Error", "No data to export!")
            return

        # Ask user for save location
        file_path = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel Files", "*.xlsx")],
            title="Save as"
        )

        if not file_path:
            return  # User canceled

        try:
            # Export DataFrame to Excel
            self.df.to_excel(file_path, index=False, engine="openpyxl")

            # Adjust Column Widths
            workbook = load_workbook(file_path)
            sheet = workbook.active

            for col in sheet.columns:
                max_length = 0
                col_letter = col[0].column_letter  # Get column letter
                for cell in col:
                    if cell.value:
                        max_length = max(max_length, len(str(cell.value)))
                sheet.column_dimensions[col_letter].width = max_length + 2  # Add padding

            workbook.save(file_path)
            messagebox.showinfo("Success", f"Data exported successfully to {file_path}")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to export data:\n{e}")

# Run Tkinter App
if __name__ == "__main__":
    root = tk.Tk()
    app = BranchDataApp(root)
    root.mainloop()
