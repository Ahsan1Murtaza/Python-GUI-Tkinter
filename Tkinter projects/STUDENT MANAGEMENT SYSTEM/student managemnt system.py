from tkinter import *
from tkinter import ttk
import mysql.connector
import tkinter.messagebox as tmsg


def display_data():

    for item in s_table.get_children(): # DELETNG ALL ITEMS 
        s_table.delete(item)

    my_con=mysql.connector.connect(host="localhost",user="root",password="password",database="data",port=3306)

    my_cursor=my_con.cursor()
    my_cursor.execute("SELECT * FROM student")
    result=my_cursor.fetchall()
    for i in result:
        s_table.insert("",END,values=i)

def clear_data():
    roll_entry.delete(0,END)
    name_entry.delete(0,END)
    age_entry.delete(0,END)
    for item in s_table.get_children(): # DELETNG ALL ITEMS 
        s_table.delete(item)

def add_data():
    roll=roll_var.get()
    name=name_var.get()
    age=age_var.get()
    try:
        if int(roll) and name and int(age):
            my_con=mysql.connector.connect(host="localhost",user="root",password="password",database="data",port=3306)

            my_cursor=my_con.cursor()
            my_cursor.execute(f"INSERT INTO student (roll,name,age) VALUES ('{roll}','{name}','{age}')")
            my_con.commit() 
            display_data()
    except:
        tmsg.showinfo("Error","Enter correct Data")

def delete_data():
    roll=roll_var.get()
    name=name_var.get()
    age=age_var.get()
    try:
        if int(roll):
            my_con=mysql.connector.connect(host="localhost",user="root",password="password",database="data",port=3306)

            my_cursor=my_con.cursor()
            my_cursor.execute(f"DELETE FROM student WHERE roll={roll}")
            my_con.commit()
            display_data() 
    except:
        tmsg.showinfo("Error","Entry not found")
    

root=Tk()

# MAIN FRAME
main_frame=Frame(root)
main_frame.pack()

# HEADING LABEL
heading_label=Label(main_frame,text="STUDENT MANAGEMENT SYSTEM")
heading_label.pack(fill=X)

# LEFT FRAME
left_frame=Frame(main_frame)
left_frame.pack(side=LEFT,padx=10)

# RIGHT FRAME
right_frame=Frame(main_frame)
right_frame.pack(side=LEFT)

# ENTRY VARIABLES
roll_var=StringVar()
name_var=StringVar()
age_var=StringVar()

# LABELS FOR ENTRIES
roll_label=Label(left_frame,text="Roll Number")
roll_label.grid(row=0,column=0,pady=10)
name_label=Label(left_frame,text="Student Name")
name_label.grid(row=1,column=0,pady=10)
age_label=Label(left_frame,text="Student Age")
age_label.grid(row=2,column=0,pady=10)

# ENTRIES
roll_entry=Entry(left_frame,textvariable=roll_var)
roll_entry.grid(row=0,column=1,pady=10)
name_entry=Entry(left_frame,textvariable=name_var)
name_entry.grid(row=1,column=1,pady=10)
age_entry=Entry(left_frame,textvariable=age_var)
age_entry.grid(row=2,column=1,pady=10)


# BUTTONS
add_button=Button(left_frame,text="ADD",command=add_data)
add_button.grid(row=3,column=0)

display_button=Button(left_frame,text="DISPLAY",command=display_data)
display_button.grid(row=3,column=1)

clear_button=Button(left_frame,text="CLEAR",command=clear_data)
clear_button.grid(row=3,column=2)

delete_button=Button(left_frame,text="DELETE",command=delete_data)
delete_button.grid(row=4,column=0)
# s_table
s_table=ttk.Treeview(right_frame,columns=("roll","name","age"))
s_table.heading("roll",text="ROLL NUMBER")
s_table.heading("name",text="STUDENT NAME")
s_table.heading("age",text="AGE")
s_table.pack()


root.mainloop()

