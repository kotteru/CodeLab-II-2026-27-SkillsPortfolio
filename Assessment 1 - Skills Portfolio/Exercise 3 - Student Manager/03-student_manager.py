# CODELAB II ASSESSMENT 01                                                              
#           ...       ....
#        ...   ..   ..    ...
#       .        . .  o      .
#      .          v           .
#      . o       ___     o    .
#      .     _---   -_      .
#     o .   /^        '\     .
#        . /   _- /|.  |  o
#          |f1/0   @\Y?u\
#      o   /u'\_ v _/ f:j|    o
#         /!#%|'-_- '\%k*|
#     o   |*@/        \_/
#         \)&|           
#
# Creative Computing Y2 G2 - Miguel Abelardo L Camilo
# Exercise 3: Student Manager

import os
import tkinter as tk
from tkinter import ttk, messagebox

###############################
###### DECLARE VARIABLES ######
###############################


students = []                   # list of dictionaries, one per student
mode = "add"                    # tracks if the form is being used to "add" or "update"
edit_student = None             # the student currently being updated

FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "studentMarks.txt")     # file sits next to this program
# REFERENCE FOR USING os.path TO FIND studentMarks.txt NEXT TO THIS PROGRAM
# Python Software Foundation (2026). os.path - Common pathname manipulations. [online] Python documentation.
# Available at: https://docs.python.org/3/library/os.path.html [Accessed 27 Nov. 2026].

#####################
###### STYLING ######
#####################

NAVY = "#232836"
YELLOW = "#FFC152"
GREEN = "#5DD299"
BLUE = "#66A7F2"
PINK = "#F1D2F1"
ORANGE = "#FE774C"
RED = "#E5484D"

###############################
###### DEFINE FUNCTIONS #######
###############################

# ---------- FILE HANDLING ---------- #
def load_students():                            # reads the text file into the students list
    global students
    students = []
    try:
        file = open(FILE_NAME, "r")
        lines = file.readlines()
        file.close()
    except FileNotFoundError:
        messagebox.showerror("File not found", "Could not find studentMarks.txt\nMake sure it is in the same folder as this program.")
        return

    for line in lines[1:]:                      # [1:] skips the first line because that is just the number of students
        line = line.strip()
        if line == "":                          # ignore blank lines
            continue
        parts = line.split(",")
        if len(parts) != 6:                     # ignore lines that are not formatted properly
            continue
        try:
            student = {
                "code": int(parts[0]),
                "name": parts[1],
                "c1": int(parts[2]),
                "c2": int(parts[3]),
                "c3": int(parts[4]),
                "exam": int(parts[5])
            }
            students.append(student)
        except ValueError:                      # a mark was not a number so skip the line
            continue

def save_students():                            # writes the students list back into the text file
    file = open(FILE_NAME, "w")
    file.write(str(len(students)) + "\n")       # first line is the number of students
    for s in students:
        file.write(f"{s['code']},{s['name']},{s['c1']},{s['c2']},{s['c3']},{s['exam']}\n")
    file.close()


# ---------- CALCULATIONS ---------- #
def coursework(s):                              # total coursework mark (out of 60)
    return s["c1"] + s["c2"] + s["c3"]

def total(s):                                   # overall mark (out of 160)
    return coursework(s) + s["exam"]

def percentage(s):                              # percentage based on potential total of 160 marks
    return total(s) / 160 * 100

def get_grade(p):                               # works out the grade from a percentage
    if p >= 70:
        return "A"
    elif p >= 60:
        return "B"
    elif p >= 50:
        return "C"
    elif p >= 40:
        return "D"
    else:
        return "F"

def find_students(text):                        # finds students by student number or part of their name
    text = text.strip().lower()
    results = []
    if text == "":
        return results
    for s in students:
        if text == str(s["code"]) or text in s["name"].lower():
            results.append(s)
    return results


# ---------- RESULTS ---------- #
def show_table(student_list, summary_text):     # fills the table and the two summary cards
    for row in tree.get_children():             # clear old rows first
        tree.delete(row)

    percent_sum = 0
    for s in student_list:
        p = percentage(s)
        grade = get_grade(p)
        tree.insert("", tk.END, values=(s["name"], s["code"], coursework(s), s["exam"], f"{p:.1f}%", grade), tags=(grade,))
        percent_sum += p

    count = len(student_list)
    if count > 0:
        average = percent_sum / count
    else:
        average = 0                             # avoids dividing by zero
    card1.config(text=f"{summary_text}\n{count}")
    card2.config(text=f"Average mark\n{average:.1f}%")

def show_page(title, bar, page, button_number):     # switches page, toolbar and highlights the menu button
    title_label.config(text=title)
    bar.tkraise()
    page.tkraise()
    for b in menu_buttons:                          # reset all buttons then highlight the chosen one
        b.config(bg=NAVY, fg="white")
    menu_buttons[button_number].config(bg=PINK, fg=NAVY)


#########################
###### MENU ITEMS #######
#########################

# ---------- TASK 1. View all student Records ---------- #
def menu_all():                                             
    show_page("All Student Records", blank_bar, table_frame, 0)
    show_table(students, "Students in class")

# ---------- TASK 2. view individual student record ---------- #
def menu_find():                                             
    show_page("Find a Student", search_bar, table_frame, 1)
    search_entry.delete(0, tk.END)
    show_table(students, "Students shown")

def do_search():
    text = search_entry.get()
    if text.strip() == "":
        messagebox.showinfo("Search", "Please type a student name or number.")
        return
    results = find_students(text)
    if len(results) == 0:
        messagebox.showinfo("Search", "No student found.")
    else:
        show_table(results, "Students found")

# ---------- TASK 3. highest total score ---------- #
def menu_highest():                                         
    show_page("Highest Overall Mark", blank_bar, table_frame, 2)
    if len(students) == 0:
        show_table([], "Students shown")
        return
    best = max(total(s) for s in students)
    results = [s for s in students if total(s) == best]     # list in case two students are tied
    show_table(results, "Students shown")

# ---------- TASK 4. lowest total score ---------- #
def menu_lowest():     
    show_page("Lowest Overall Mark", blank_bar, table_frame, 3)
    if len(students) == 0:
        show_table([], "Students shown")
        return
    worst = min(total(s) for s in students)
    results = [s for s in students if total(s) == worst]
    show_table(results, "Students shown")


#################################
###### EXTENSION PROBLEMS #######
#################################

# ---------- TASK 5. sort student records ---------- #
def menu_sort():     
    show_page("Sort Student Records", sort_bar, table_frame, 4)
    show_table(students, "Students in class")

def do_sort(reverse):     # reverse False = ascending, True = descending
    choice = sort_choice.get()
    if choice == "Name":
        sorted_list = sorted(students, key=lambda s: s["name"].lower(), reverse=reverse)
    elif choice == "Student number":
        sorted_list = sorted(students, key=lambda s: s["code"], reverse=reverse)
    else:
        sorted_list = sorted(students, key=lambda s: percentage(s), reverse=reverse)
    show_table(sorted_list, "Students in class")

# ---------- TASK 6. add a student record ---------- #
def menu_add():     
    global mode, edit_student
    mode = "add"
    edit_student = None
    clear_form()
    save_btn.config(text="Add student", bg=GREEN)
    show_page("Add a Student", blank_edit_bar, edit_frame, 5)

# ---------- TASK 7. delete a student record ---------- #
def menu_delete():     
    show_page("Delete a Student", delete_bar, table_frame, 6)
    delete_entry.delete(0, tk.END)
    show_table(students, "Students in class")

def do_delete():
    text = delete_entry.get()
    if text.strip() == "":
        messagebox.showinfo("Delete", "Please type a student name or number.")
        return
    results = find_students(text)
    if len(results) == 0:
        messagebox.showinfo("Delete", "No student found.")
    elif len(results) > 1:     # more than one match so the user needs to be more specific
        messagebox.showinfo("Delete", "More than one student matches. Please use the student number.")
    else:
        s = results[0]
        sure = messagebox.askyesno("Delete", f"Delete {s['name']} ({s['code']})?")
        if sure:
            students.remove(s)
            save_students()     # edits need to be saved to the file
            delete_entry.delete(0, tk.END)
            show_table(students, "Students in class")

# ---------- TASK 8. update a student record ---------- #
def menu_update():     
    global mode, edit_student
    mode = "update"
    edit_student = None
    clear_form()
    update_entry.delete(0, tk.END)
    save_btn.config(text="Save changes", bg=ORANGE)
    show_page("Update a Student", update_bar, edit_frame, 7)

def load_for_update():     # finds the student and puts their details in the form
    global edit_student
    results = find_students(update_entry.get())
    if len(results) == 0:
        messagebox.showinfo("Update", "No student found.")
    elif len(results) > 1:
        messagebox.showinfo("Update", "More than one student matches. Please use the student number.")
    else:
        edit_student = results[0]
        s = edit_student
        fill_form([s["name"], s["code"], s["c1"], s["c2"], s["c3"], s["exam"]])


# ---------- form (used for add and update) ---------- #
def clear_form():
    for e in entries:
        e.delete(0, tk.END)

def fill_form(values):
    clear_form()
    for i in range(len(values)):
        entries[i].insert(0, str(values[i]))

def read_form():     # checks everything typed in is valid, returns a student dictionary or None
    name = entries[0].get().strip()
    if name == "" or "," in name:     # commas would break the text file
        messagebox.showerror("Error", "Please enter a name (no commas).")
        return None

    try:
        code = int(entries[1].get())
    except ValueError:
        messagebox.showerror("Error", "Student number must be a whole number.")
        return None
    if code < 1000 or code > 9999:
        messagebox.showerror("Error", "Student number must be between 1000 and 9999.")
        return None
    for s in students:     # student numbers must be unique
        if s["code"] == code and s is not edit_student:
            messagebox.showerror("Error", "That student number is already used.")
            return None

    marks = []
    for i in range(2, 5):     # three coursework marks out of 20
        try:
            mark = int(entries[i].get())
        except ValueError:
            messagebox.showerror("Error", "Coursework marks must be whole numbers.")
            return None
        if mark < 0 or mark > 20:
            messagebox.showerror("Error", "Coursework marks must be between 0 and 20.")
            return None
        marks.append(mark)

    try:
        exam = int(entries[5].get())
    except ValueError:
        messagebox.showerror("Error", "Exam mark must be a whole number.")
        return None
    if exam < 0 or exam > 100:
        messagebox.showerror("Error", "Exam mark must be between 0 and 100.")
        return None

    return {"code": code, "name": name, "c1": marks[0], "c2": marks[1], "c3": marks[2], "exam": exam}

def save_form():
    global edit_student
    new_student = read_form()
    if new_student is None:     # something was invalid so stop
        return

    if mode == "add":
        students.append(new_student)
        save_students()
        messagebox.showinfo("Added", f"{new_student['name']} has been added.")
        clear_form()
    else:
        if edit_student is None:
            messagebox.showinfo("Update", "Please find a student to update first.")
            return
        position = students.index(edit_student)
        students[position] = new_student     # replaces the old record
        edit_student = new_student
        save_students()
        messagebox.showinfo("Updated", f"{new_student['name']} has been updated.")


############################
###### CREATE WINDOW #######
############################

root = tk.Tk()
root.title("Student Manager")
root.geometry("1000x650")
root.resizable(False, False)

# TABLE STYLING
style = ttk.Style()
style.theme_use("clam")     # clam lets us change the table colours
style.configure("Treeview", rowheight=32, font=("Roboto", 12), fieldbackground="white")
style.configure("Treeview.Heading", font=("Roboto", 12, "bold"), background=NAVY, foreground="white")

# SIDEBAR
sidebar = tk.Frame(root, bg=NAVY)
sidebar.place(x=0, y=0, width=220, height=650)

logo = tk.Label(sidebar, text="Student\nManager", font=("Roboto", 22, "bold"), bg=NAVY, fg=PINK)
logo.place(x=10, y=20, width=200, height=70)

menu_items = [
    ("1  View all records", menu_all),
    ("2  Find a student", menu_find),
    ("3  Highest mark", menu_highest),
    ("4  Lowest mark", menu_lowest),
    ("5  Sort records", menu_sort),
    ("6  Add a student", menu_add),
    ("7  Delete a student", menu_delete),
    ("8  Update a student", menu_update)
]
menu_buttons = []
for i in range(len(menu_items)):     # makes one button for each menu item
    b = tk.Button(sidebar, text=menu_items[i][0], font=("Roboto", 14), bg=NAVY, fg="white",
                  activebackground=PINK, bd=0, anchor="w", padx=15, command=menu_items[i][1])
    b.place(x=0, y=110 + i * 55, width=220, height=48)
    menu_buttons.append(b)

# MAIN AREA
main = tk.Frame(root, bg="white")
main.place(x=220, y=0, width=780, height=650)

title_label = tk.Label(main, text="", font=("Roboto", 26, "bold"), bg="white", fg=NAVY, anchor="w")
title_label.place(x=20, y=20, width=740, height=45)

# --- table page (used by menu items 1, 2, 3, 4, 5 and 7) ---
table_frame = tk.Frame(main, bg="white")
table_frame.place(x=20, y=80, width=740, height=550)

# toolbars all sit in the same spot, tkraise picks which one is on top
blank_bar = tk.Frame(table_frame, bg="white")
blank_bar.place(x=0, y=0, width=740, height=50)

search_bar = tk.Frame(table_frame, bg="white")
search_bar.place(x=0, y=0, width=740, height=50)
search_entry = tk.Entry(search_bar, font=("Roboto", 16), bg=PINK)
search_entry.place(x=0, y=5, width=300, height=40)
search_btn = tk.Button(search_bar, text="Search name / number", font=("Roboto", 13), bg=BLUE, command=do_search)
search_btn.place(x=320, y=5, width=220, height=40)
showall_btn = tk.Button(search_bar, text="Show all", font=("Roboto", 13), bg=YELLOW,
                        command=lambda: show_table(students, "Students shown"))
showall_btn.place(x=560, y=5, width=120, height=40)

sort_bar = tk.Frame(table_frame, bg="white")
sort_bar.place(x=0, y=0, width=740, height=50)
sort_choice = tk.StringVar(value="Name")     # holds what to sort by
sort_menu = tk.OptionMenu(sort_bar, sort_choice, "Name", "Student number", "Overall percentage")
sort_menu.config(font=("Roboto", 13), bg=PINK)
sort_menu.place(x=0, y=5, width=240, height=40)
asc_btn = tk.Button(sort_bar, text="Ascending", font=("Roboto", 13), bg=BLUE, command=lambda: do_sort(False))
asc_btn.place(x=260, y=5, width=140, height=40)
desc_btn = tk.Button(sort_bar, text="Descending", font=("Roboto", 13), bg=GREEN, command=lambda: do_sort(True))
desc_btn.place(x=420, y=5, width=140, height=40)

delete_bar = tk.Frame(table_frame, bg="white")
delete_bar.place(x=0, y=0, width=740, height=50)
delete_entry = tk.Entry(delete_bar, font=("Roboto", 16), bg=PINK)
delete_entry.place(x=0, y=5, width=300, height=40)
delete_btn = tk.Button(delete_bar, text="Delete student", font=("Roboto", 13), bg=ORANGE, command=do_delete)
delete_btn.place(x=320, y=5, width=180, height=40)

# the table itself
columns = ("Name", "Number", "Coursework /60", "Exam /100", "Overall %", "Grade")
tree = ttk.Treeview(table_frame, columns=columns, show="headings")
widths = [190, 90, 140, 100, 100, 80]
for i in range(len(columns)):
    tree.heading(columns[i], text=columns[i])
    tree.column(columns[i], width=widths[i], anchor="center")
tree.place(x=0, y=60, width=720, height=380)

scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
scrollbar.place(x=720, y=60, width=20, height=380)
tree.config(yscrollcommand=scrollbar.set)

# each grade gets its own row colour
tree.tag_configure("A", background=GREEN)
tree.tag_configure("B", background=BLUE)
tree.tag_configure("C", background=YELLOW)
tree.tag_configure("D", background=ORANGE)
tree.tag_configure("F", background=RED)

# summary cards
card1 = tk.Label(table_frame, text="", font=("Roboto", 16, "bold"), bg=PINK, fg=NAVY)
card1.place(x=0, y=460, width=360, height=80)
card2 = tk.Label(table_frame, text="", font=("Roboto", 16, "bold"), bg=PINK, fg=NAVY)
card2.place(x=380, y=460, width=360, height=80)

# --- form page (used by menu items 6 and 8) ---
edit_frame = tk.Frame(main, bg="white")
edit_frame.place(x=20, y=80, width=740, height=550)

blank_edit_bar = tk.Frame(edit_frame, bg="white")
blank_edit_bar.place(x=0, y=0, width=740, height=50)

update_bar = tk.Frame(edit_frame, bg="white")
update_bar.place(x=0, y=0, width=740, height=50)
update_label = tk.Label(update_bar, text="Student name / number:", font=("Roboto", 13), bg="white", fg=NAVY, anchor="w")
update_label.place(x=0, y=5, width=220, height=40)
update_entry = tk.Entry(update_bar, font=("Roboto", 16), bg=PINK)
update_entry.place(x=230, y=5, width=220, height=40)
load_btn = tk.Button(update_bar, text="Load", font=("Roboto", 13), bg=BLUE, command=load_for_update)
load_btn.place(x=470, y=5, width=120, height=40)

field_names = ["Name", "Student number", "Coursework 1 (/20)", "Coursework 2 (/20)", "Coursework 3 (/20)", "Exam mark (/100)"]
entries = []     # entry boxes in the same order as field_names
for i in range(len(field_names)):
    lbl = tk.Label(edit_frame, text=field_names[i], font=("Roboto", 14), bg="white", fg=NAVY, anchor="w")
    lbl.place(x=0, y=75 + i * 62, width=230, height=40)
    e = tk.Entry(edit_frame, font=("Roboto", 16), bg=PINK)
    e.place(x=240, y=75 + i * 62, width=300, height=40)
    entries.append(e)

save_btn = tk.Button(edit_frame, text="Add student", font=("Roboto", 16, "bold"), bg=GREEN, command=save_form)
save_btn.place(x=240, y=465, width=300, height=55)

###########################
###### PROGRAM START ######
###########################
load_students()
menu_all()     # starts on the "view all records" page

# run window
root.mainloop()
