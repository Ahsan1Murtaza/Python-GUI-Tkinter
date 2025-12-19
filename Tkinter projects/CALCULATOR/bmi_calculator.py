from tkinter import *
import tkinter.messagebox as tmsg
root=Tk()
root.title("BMI Calculator - AHSAN")
root.geometry("350x200")
root.config(background="Grey")

# BUTTON ACTION
def calculate():
    try:
        height_value=int(e1_value.get())
        weight_value=int(e2_value.get())
    except Exception as e:
        if e1_value.get()=="" or e2_value.get()=="":
            tmsg.showinfo("No value found","Bhai kuch likh tu le invisible hai kia")
        else:
            tmsg.showinfo("ERROR","Andhe nazar nahi ata ab kia bolo mai")
    else:
        print(height_value)
        print(weight_value)
        bmi=(weight_value/(height_value*height_value))*10000
        if bmi>=18.5 and bmi<=24.9:
            tmsg.showinfo("Healthy","You are healthy")
        elif bmi>=25 and bmi<=29.9:
            tmsg.showinfo("Over weight","You are overweight")
        elif bmi>=30 and bmi<=39.9:
            tmsg.showinfo("Obese","You are obese")
        elif bmi<18.5:
            tmsg.showinfo("Under weight","You are Under Weight")

        else:
            tmsg.showinfo("Not human","Bhai tu ilaj karwa apna")

def clear():
    if e1_value.get()=="" or e2_value.get()=="":
        tmsg.showinfo("Already clear","Khali hai bhai khali hai")
    else:
        e1_value.set("")
        e2_value.set("")

# HEADING LABEL
l1=Label(root,text="BMI CALCULATOR",fg="white",bg="Blue",font="Helvetica 20 bold",pady=20).grid(row=0,column=1)

# ENTRY WIDGETS VALUES
e1_value=StringVar()
e2_value=StringVar()

# LABELS AND ENTRY WIDGETS
height=Label(root,text="Height",background="grey",justify=LEFT).grid(row=1,column=0,pady=10)
e1=Entry(root,textvariable=e1_value).grid(row=1,column=1)
weight=Label(root,text="Weight",background="grey").grid(row=2,column=0,pady=10)
e2=Entry(root,textvariable=e2_value).grid(row=2,column=1)

# BUTTON
b1=Button(text="Clear",command=clear).grid(row=3,column=0,pady=10)
b2=Button(text="Calculate BMI",command=calculate).grid(row=3,column=1,pady=10)


root.mainloop()