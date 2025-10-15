import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import os

# BMI Categories
BMI_CATEGORIES = {
    'Underweight': (0, 18.5),
    'Normal': (18.5, 25),
    'Overweight': (25, 30),
    'Obese': (30, float('inf'))
}

class BMICalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("BMI Calculator")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        
        # Database setup
        self.db_file = 'bmi_data.db'
        self.init_database()
        
        self.create_widgets()
    
    def init_database(self):
        """Initialize SQLite database."""
        try:
            self.conn = sqlite3.connect(self.db_file)
            cursor = self.conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS bmi_entries (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    date TEXT NOT NULL,
                    weight REAL NOT NULL,
                    height REAL NOT NULL,
                    bmi REAL NOT NULL,
                    category TEXT NOT NULL
                )
            ''')
            self.conn.commit()
        except sqlite3.Error as e:
            messagebox.showerror("Database Error", f"Failed to initialize database: {e}")
            self.root.quit()
    
    def validate_inputs(self, name, weight, height):
        """Validate user inputs."""
        if not name.strip():
            raise ValueError("Name is required.")
        try:
            weight = float(weight)
            height = float(height)
            if not (10 <= weight <= 300):
                raise ValueError("Weight must be between 10 and 300 kg.")
            if not (0.5 <= height <= 2.5):
                raise ValueError("Height must be between 0.5 and 2.5 m.")
            if height == 0:
                raise ValueError("Height cannot be zero.")
            return weight, height
        except ValueError as e:
            if "could not convert" in str(e):
                raise ValueError("Weight and height must be numeric.")
            raise e
    
    def calculate_bmi(self, weight, height):
        """Calculate BMI."""
        return round(weight / (height ** 2), 2)
    
    def categorize_bmi(self, bmi):
        """Categorize BMI."""
        for category, (low, high) in BMI_CATEGORIES.items():
            if low <= bmi < high:
                return category
        return "Obese"  # Fallback for bmi >= 30
    
    def save_entry(self, name, weight, height, bmi, category):
        """Save entry to database."""
        try:
            cursor = self.conn.cursor()
            date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            cursor.execute('''
                INSERT INTO bmi_entries (name, date, weight, height, bmi, category)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (name.strip(), date, weight, height, bmi, category))
            self.conn.commit()
            return True
        except sqlite3.Error as e:
            messagebox.showerror("Database Error", f"Failed to save data: {e}")
            return False
    
    def create_widgets(self):
        """Create GUI widgets."""
        # Title
        title_label = ttk.Label(self.root, text="BMI Calculator", font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        # Disclaimer
        disclaimer = ttk.Label(self.root, text="BMI is a general indicator. Consult a doctor for advice.", 
                               font=("Arial", 9), foreground="gray")
        disclaimer.pack(pady=5)
        
        # Input Frame
        input_frame = ttk.LabelFrame(self.root, text="Enter Your Details", padding=10)
        input_frame.pack(pady=10, padx=20, fill="x")
        
        ttk.Label(input_frame, text="Full Name:").grid(row=0, column=0, sticky="w", pady=5)
        self.name_entry = ttk.Entry(input_frame, width=30)
        self.name_entry.grid(row=0, column=1, pady=5, padx=5)
        
        ttk.Label(input_frame, text="Weight (kg):").grid(row=1, column=0, sticky="w", pady=5)
        self.weight_entry = ttk.Entry(input_frame, width=30)
        self.weight_entry.grid(row=1, column=1, pady=5, padx=5)
        
        ttk.Label(input_frame, text="Height (m):").grid(row=2, column=0, sticky="w", pady=5)
        self.height_entry = ttk.Entry(input_frame, width=30)
        self.height_entry.grid(row=2, column=1, pady=5, padx=5)
        
        # Calculate Button
        calc_btn = ttk.Button(self.root, text="Calculate BMI", command=self.calculate)
        calc_btn.pack(pady=10)
        
        # Result Frame
        self.result_frame = ttk.LabelFrame(self.root, text="Results", padding=10)
        self.result_frame.pack(pady=10, padx=20, fill="x")
        self.result_label = ttk.Label(self.result_frame, text="Enter details and click Calculate.", 
                                      font=("Arial", 12))
        self.result_label.pack()
        
        # History Button
        history_btn = ttk.Button(self.root, text="View History", command=self.view_history)
        history_btn.pack(pady=10)
    
    def calculate(self):
        """Handle BMI calculation."""
        try:
            name = self.name_entry.get()
            weight_str = self.weight_entry.get()
            height_str = self.height_entry.get()
            
            weight, height = self.validate_inputs(name, weight_str, height_str)
            
            bmi = self.calculate_bmi(weight, height)
            category = self.categorize_bmi(bmi)
            
            # Display results
            self.result_label.config(text=f"BMI: {bmi}\nCategory: {category}")
            
            # Color-code category
            color_map = {'Underweight': 'red', 'Normal': 'green', 'Overweight': 'orange', 'Obese': 'red'}
            self.result_label.config(foreground=color_map.get(category, 'black'))
            
            # Save to DB
            if self.save_entry(name, weight, height, bmi, category):
                messagebox.showinfo("Success", "BMI calculated and saved!")
            else:
                messagebox.showwarning("Warning", "BMI calculated but save failed.")
                
        except ValueError as e:
            messagebox.showerror("Input Error", str(e))
        except Exception as e:
            messagebox.showerror("Calculation Error", f"An error occurred: {e}")
    
    def view_history(self):
        """Open history window."""
        history_window = tk.Toplevel(self.root)
        history_window.title("BMI History")
        history_window.geometry("800x600")
        
        # Name selection
        ttk.Label(history_window, text="Select User:").pack(pady=5)
        self.user_combo = ttk.Combobox(history_window, width=30)
        self.user_combo.pack(pady=5)
        self.load_users()
        self.user_combo.bind('<<ComboboxSelected>>', lambda e: self.load_user_data(history_window))
        
        # Data Frame
        data_frame = ttk.LabelFrame(history_window, text="Historical Data", padding=10)
        data_frame.pack(pady=10, fill="both", expand=True)
        
        # Treeview for table
        columns = ('Date', 'Weight (kg)', 'Height (m)', 'BMI', 'Category')
        self.tree = ttk.Treeview(data_frame, columns=columns, show='headings', height=10)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
        self.tree.pack(side="left", fill="both", expand=True)
        
        # Scrollbar for tree
        scrollbar = ttk.Scrollbar(data_frame, orient="vertical", command=self.tree.yview)
        scrollbar.pack(side="right", fill="y")
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Stats Label
        self.stats_label = ttk.Label(history_window, text="No data selected.", font=("Arial", 10))
        self.stats_label.pack(pady=5)
        
        # Graph Frame
        graph_frame = ttk.LabelFrame(history_window, text="BMI Trend", padding=10)
        graph_frame.pack(pady=10, fill="both", expand=True)
        self.graph_canvas = None  # Will be set when plotting
    
    def load_users(self):
        """Load unique users from DB."""
        try:
            cursor = self.conn.cursor()
            cursor.execute("SELECT DISTINCT name FROM bmi_entries ORDER BY name")
            users = [row[0] for row in cursor.fetchall()]
            self.user_combo['values'] = users
            if users:
                self.user_combo.current(0)
                self.load_user_data(self.user_combo.master)  # Load first user
        except sqlite3.Error as e:
            messagebox.showerror("DB Error", f"Failed to load users: {e}")
    
    def load_user_data(self, parent_window):
        """Load and display data for selected user."""
        selected_user = self.user_combo.get()
        if not selected_user:
            return
        
        try:
            cursor = self.conn.cursor()
            cursor.execute('''
                SELECT date, weight, height, bmi, category FROM bmi_entries 
                WHERE name = ? ORDER BY date DESC
            ''', (selected_user,))
            rows = cursor.fetchall()
            
            # Clear tree
            for item in self.tree.get_children():
                self.tree.delete(item)
            
            # Populate tree
            for row in rows:
                self.tree.insert('', "end", values=row)
            
            # Calculate stats
            if rows:
                bmis = [row[3] for row in rows]
                avg_bmi = round(sum(bmis) / len(bmis), 2)
                latest_bmi = rows[0][3]  # First row is latest
                count = len(rows)
                self.stats_label.config(
                    text=f"Entries: {count} | Average BMI: {avg_bmi} | Latest BMI: {latest_bmi}"
                )
                
                # Plot graph
                self.plot_trend(rows, selected_user)
            else:
                self.stats_label.config(text="No data for this user.")
                if self.graph_canvas:
                    self.graph_canvas.get_tk_widget().destroy()
                    self.graph_canvas = None
                
        except sqlite3.Error as e:
            messagebox.showerror("DB Error", f"Failed to load data: {e}")
    
    def plot_trend(self, rows, user_name):
        """Plot BMI trend using Matplotlib."""
        if self.graph_canvas:
            self.graph_canvas.get_tk_widget().destroy()
        
        dates = [row[0] for row in rows]
        bmis = [row[3] for row in rows]
        
        fig, ax = plt.subplots(figsize=(8, 4))
        ax.plot(dates, bmis, marker='o', linestyle='-', color='b')
        ax.set_title(f"BMI Trend for {user_name}")
        ax.set_xlabel("Date")
        ax.set_ylabel("BMI")
        ax.grid(True)
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        # Embed in Tkinter
        self.graph_canvas = FigureCanvasTkAgg(fig, self.root)  # Note: Embed in history window's parent
        self.graph_canvas.draw()
        self.graph_canvas.get_tk_widget().pack()  # Pack in the graph frame (adjust if needed)
    
    def __del__(self):
        """Close DB connection on exit."""
        if hasattr(self, 'conn'):
            self.conn.close()

def main():
    root = tk.Tk()
    app = BMICalculatorApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()