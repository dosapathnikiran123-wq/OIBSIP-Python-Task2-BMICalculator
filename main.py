import tkinter as tk
from tkinter import messagebox
from datetime import datetime

from database import create_database, save_record
from graph import show_graph

create_database()


def calculate_bmi():
    try:
        name = name_entry.get().strip()

        if name == "":
            messagebox.showerror("Error", "Please enter your name.")
            return

        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if weight <= 0 or height <= 0:
            messagebox.showerror(
                "Error",
                "Weight and height must be greater than 0."
            )
            return

        bmi = weight / (height ** 2)

        if bmi < 18.5:
            category = "Underweight"
            color = "orange"

        elif bmi < 25:
            category = "Normal"
            color = "green"

        elif bmi < 30:
            category = "Overweight"
            color = "blue"

        else:
            category = "Obese"
            color = "red"

        result_label.config(
            text=f"BMI: {bmi:.2f}\nCategory: {category}",
            fg=color
        )

        save_record(
            name,
            weight,
            height,
            bmi,
            datetime.now().strftime("%Y-%m-%d %H:%M")
        )

        messagebox.showinfo(
            "Success",
            "BMI record saved successfully."
        )

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter valid numeric values."
        )

    except Exception as e:
        messagebox.showerror(
            "Database Error",
            str(e)
        )


def display_graph():
    name = name_entry.get().strip()

    if name == "":
        messagebox.showerror(
            "Error",
            "Please enter your name."
        )
        return

    success = show_graph(name)

    if not success:
        messagebox.showinfo(
            "No Data",
            "No BMI history found for this user."
        )


root = tk.Tk()
root.title("Advanced BMI Calculator")
root.geometry("400x420")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Advanced BMI Calculator",
    font=("Arial", 18, "bold")
)
title.pack(pady=15)

tk.Label(root, text="Name").pack()
name_entry = tk.Entry(root, width=30)
name_entry.pack(pady=5)

tk.Label(root, text="Weight (kg)").pack()
weight_entry = tk.Entry(root, width=30)
weight_entry.pack(pady=5)

tk.Label(root, text="Height (m)").pack()
height_entry = tk.Entry(root, width=30)
height_entry.pack(pady=5)

calculate_btn = tk.Button(
    root,
    text="Calculate BMI",
    command=calculate_bmi,
    bg="lightgreen",
    width=20
)
calculate_btn.pack(pady=15)

graph_btn = tk.Button(
    root,
    text="Show BMI Trend",
    command=display_graph,
    bg="lightblue",
    width=20
)
graph_btn.pack()

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 14, "bold")
)
result_label.pack(pady=25)

root.mainloop()