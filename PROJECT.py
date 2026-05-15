import tkinter as tk
from tkinter import messagebox

# list to store students
students = []

# function to add student


def add_student():
    name = entry_name.get()
    sid = entry_id.get()
    email = entry_email.get()
    phone = entry_phone.get()
    course = entry_course.get()
    year = entry_year.get()
    gpa = entry_gpa.get()
    status = entry_status.get()

    # simple validation
    if name == "" or sid == "" or email == "" or phone == "" or course == "" or year == "" or gpa == "" or status == "":
        messagebox.showwarning("Warning", "Please fill in all fields.")
        return

    try:
        gpa_val = float(gpa)
        if gpa_val < 0 or gpa_val > 4:
            messagebox.showerror("Error", "GPA must be between 0.0 and 4.0")
            return
    except:
        messagebox.showerror("Error", "GPA must be a number")
        return

    student = {
        "name": name,
        "id": sid,
        "email": email,
        "phone": phone,
        "course": course,
        "year": year,
        "gpa": gpa,
        "status": status
    }

    students.append(student)
    display_students()
    clear_fields()


# display all students
def display_students():
    text_area.delete(1.0, tk.END)

    count = 1
    for s in students:
        text_area.insert(tk.END, "========================================\n")
        text_area.insert(tk.END, f"STUDENT #{count}\n")
        text_area.insert(tk.END, "========================================\n")
        text_area.insert(tk.END, f"Name: {s['name']}\n")
        text_area.insert(tk.END, f"Student ID: {s['id']}\n")
        text_area.insert(tk.END, f"Email: {s['email']}\n")
        text_area.insert(tk.END, f"Phone: {s['phone']}\n")
        text_area.insert(tk.END, f"Course: {s['course']}\n")
        text_area.insert(tk.END, f"Year: {s['year']}\n")
        text_area.insert(tk.END, f"GPA: {s['gpa']}\n")
        text_area.insert(tk.END, f"Status: {s['status']}\n\n")
        count += 1

    status_label.config(text=f"Total Students: {len(students)}")


# clear input fields
def clear_fields():
    entry_name.delete(0, tk.END)
    entry_id.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_phone.delete(0, tk.END)
    entry_course.delete(0, tk.END)
    entry_year.delete(0, tk.END)
    entry_gpa.delete(0, tk.END)
    entry_status.delete(0, tk.END)


# delete last student
def delete_last():
    if len(students) > 0:
        students.pop()
        display_students()
    else:
        messagebox.showinfo("Info", "No student to delete.")


# main window
root = tk.Tk()
root.title("Student Management System")
root.geometry("700x600")

# labels and entries
tk.Label(root, text="Name").grid(row=0, column=0)
entry_name = tk.Entry(root)
entry_name.grid(row=0, column=1)

tk.Label(root, text="Student ID").grid(row=1, column=0)
entry_id = tk.Entry(root)
entry_id.grid(row=1, column=1)

tk.Label(root, text="Email").grid(row=2, column=0)
entry_email = tk.Entry(root)
entry_email.grid(row=2, column=1)

tk.Label(root, text="Phone").grid(row=3, column=0)
entry_phone = tk.Entry(root)
entry_phone.grid(row=3, column=1)

tk.Label(root, text="Course").grid(row=4, column=0)
entry_course = tk.Entry(root)
entry_course.grid(row=4, column=1)

tk.Label(root, text="Year").grid(row=5, column=0)
entry_year = tk.Entry(root)
entry_year.grid(row=5, column=1)

tk.Label(root, text="GPA").grid(row=6, column=0)
entry_gpa = tk.Entry(root)
entry_gpa.grid(row=6, column=1)

tk.Label(root, text="Status").grid(row=7, column=0)
entry_status = tk.Entry(root)
entry_status.grid(row=7, column=1)

# buttons
tk.Button(root, text="Add Student", command=add_student).grid(
    row=8, column=0, pady=10)
tk.Button(root, text="Clear Fields",
          command=clear_fields).grid(row=8, column=1)
tk.Button(root, text="Delete Last", command=delete_last).grid(row=8, column=2)

# text area with scrollbar
text_area = tk.Text(root, height=15, width=80)
text_area.grid(row=9, column=0, columnspan=3)

scroll = tk.Scrollbar(root, command=text_area.yview)
scroll.grid(row=9, column=3, sticky='ns')
text_area.config(yscrollcommand=scroll.set)

# status bar
status_label = tk.Label(root, text="Total Students: 0", anchor="w")
status_label.grid(row=10, column=0, columnspan=3, sticky="w")

root.mainloop()
