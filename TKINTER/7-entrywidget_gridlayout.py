from tkinter import*
root=Tk()
def getvals():
    print(name_value.get()) # .get() takes the value 
    print(password_value.get())

name=Label(root,text="Name")
password=Label(root,text="Password")

# storing variables
name_value=StringVar()
password_value=StringVar()

# making entry widget
name_entry=Entry(root,textvariable=name_value)
password_entry=Entry(root,textvariable=password_value)

# making buttons
Button(text="SUBMIT",command=getvals).grid(row=2)

# grid 
name.grid(row=0,column=0)
password.grid(row=1,column=0)

name_entry.grid(row=0,column=1)
password_entry.grid(row=1,column=1)


root.mainloop()