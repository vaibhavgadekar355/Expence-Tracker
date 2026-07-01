from tkinter import *
from tkinter import messagebox
import sqlite3

conn = sqlite3.connect("expence_tracker.db")
cursor = conn.cursor()

cursor.execute("""
               CREATE TABLE IF NOT EXISTS expences(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               title text,
               amount REAL,
               category TEXT,
               date TEXT)""")

conn.commit()
conn.close()



def add_expence():
    if title_variable.get() =="" or category_variable.get() == "" or date_variable.get() == "":
        messagebox.showerror("Error","All Fields Are Required")
        return
    try:
        amount = float(amount_variable.get())

    except Exception as e:
        messagebox.showerror("error",str(e))
        return
    conn =sqlite3.connect("expence_tracker.db")
    cursor = conn.cursor()

    cursor.execute("""
                   INSERT INTO expences(title, amount, category, date) VALUES (?,?,?,?)""",
                   (title_variable.get(),
                    amount,
                    category_variable.get(),
                    date_variable.get()))

    conn.commit()
    conn.close()

    messagebox.showinfo("success","Data inserted succeesfully")

    clear_fields()
    show_details()
    calculate_total()



def clear_fields():
        title_variable.set("")
        amount_variable.set("")
        category_variable.set("")
        date_variable.set("")



def show_details():
     expence_list.delete(0,END)

     conn = sqlite3.connect("expence_tracker.db")
     cursor = conn.cursor()

     cursor.execute("SELECT * FROM expences")

     row= cursor.fetchall()

     for rows in row:
          expence_list.insert(END,rows)

     conn.close()


def select_expence(event):
     try:
          selected = expence_list.get(expence_list.curselection())

          title_variable.set(selected[1])
          amount_variable.set(selected[2])
          category_variable.set(selected[3])
          date_variable.set(selected[4])

     except Exception as e:
        messagebox.showerror("Error",str(e))


def delete_data():
    try:
        selected = expence_list.get(expence_list.curselection())
        selected_id= selected[0]

        conn = sqlite3.connect("expence_tracker.db")
        cursor = conn.cursor()

        cursor.execute("DELETE FROM expences WHERE ID=?",(selected_id,))

        conn.commit()
        conn.close()

        messagebox.showinfo("Success","Data is deleted successfully")

        show_details()
        calculate_total()

    except :
         messagebox.showerror("Error","Select Expences First")

     
def Update_data():
    try:
        selected = expence_list.get(expence_list.curselection())
        selected_id = selected[0]

        conn = sqlite3.connect("expence_tracker.db")
        cursor = conn.cursor()

        cursor.execute("""
                       UPDATE expences set 
                       title=?,
                       amount=?,
                       category=?,
                       date=? 
                       Where id=?""",
                       (title_variable.get(),
                        amount_variable.get(),
                        category_variable.get(),
                        date_variable.get(),
                        selected_id))
        conn.commit()
        conn.close()
        messagebox.showinfo("success","Your Data Updates Successfully")
        clear_fields()
        show_details()
        calculate_total()

    except Exception as e:
          messagebox.showerror("Error",str(e))

   
def calculate_total():
    conn = sqlite3.connect("expence_tracker.db")
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(amount) FROM expences")
    total = cursor.fetchone()[0]

    conn.close()

    if total is None:
         total = 0

    total_prize.config(text=f"Total Expence : ₹{total}")


root= Tk()
root.title("Expence Tracker")
root.geometry("700x600")

title_variable = StringVar()
amount_variable = StringVar()
category_variable = StringVar()
date_variable = StringVar()

Label(root,text="Expence Title").pack()
Entry(root,textvariable=title_variable).pack()

Label(root,text="Amount").pack()
Entry(root,textvariable=amount_variable).pack()

Label(root,text="Category").pack()
Entry(root,textvariable=category_variable).pack()

Label(root,text="Date").pack()
Entry(root,textvariable=date_variable).pack()

total_prize= Label(root,text="Total Expenses: ₹0")
total_prize.pack()

f =Frame(root)
f.pack()

Button(f,text="Add expence" ,command=add_expence).grid(row=0,column=0)
Button(f,text="update", command=Update_data).grid(row=0,column=1)
Button(f,text="Delete", command=delete_data).grid(row=1,column=0)
Button(f,text="Clear", command=clear_fields).grid(row=1,column=1)


expence_list = Listbox(root,width=90,height=30)
expence_list.pack()

expence_list.bind("<<ListboxSelect>>", select_expence)

show_details()
calculate_total()













root.mainloop()
