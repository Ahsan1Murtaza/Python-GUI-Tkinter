from customtkinter import *

def but(val):
    current=entry.get()
    entry.delete(0,END)
    entry.insert(0,current+str(val))

def equal():
    result=eval(entry.get())
    entry.delete(0,END)
    entry.insert(0,result)

def clear():
    entry.delete(0,END)

def set_theme(choice):
    # Directly set the appearance mode based on the selected theme
    if choice == "Dark Theme":
        set_appearance_mode("dark")
    elif choice == "Light Theme":
        set_appearance_mode("light")
        
root=CTk()
root.title("Calculator")

# MAIN FRAME
frame1=CTkFrame(root)
frame1.pack()

# COMBO BOX
combo_box=CTkComboBox(frame1,values=["Dark Theme","Light Theme"],command=set_theme)
combo_box.grid(row=0,column=0,columnspan=2)




# VARIABLE
entry_var=StringVar()

# ENTRY WIDGET
entry=CTkEntry(frame1,width=290,height=40,textvariable=entry_var,text_color="pink",font=("Helvetica",20,"bold"))
entry.grid(row=1,column=0,columnspan=4,pady=10)

# BUTTONS
button7=CTkButton(frame1,text="7",width=50,height=50,corner_radius=25,fg_color="transparent",hover_color="purple",border_color="purple",border_width=2,command=lambda: but(7))
button7.grid(row=2,column=0,padx=5,pady=5)

button8=CTkButton(frame1,text="8",width=50,height=50,corner_radius=25,fg_color="transparent",hover_color="purple",border_color="purple",border_width=2,command=lambda: but(8))
button8.grid(row=2,column=1,padx=5,pady=5)

button9=CTkButton(frame1,text="9",width=50,height=50,corner_radius=25,fg_color="transparent",hover_color="purple",border_color="purple",border_width=2,command=lambda: but(9))
button9.grid(row=2,column=2,padx=5,pady=5)

button4=CTkButton(frame1,text="4",width=50,height=50,corner_radius=25,fg_color="transparent",hover_color="purple",border_color="purple",border_width=2,command=lambda: but(4))
button4.grid(row=3,column=0,padx=5,pady=5)

button5=CTkButton(frame1,text="5",width=50,height=50,corner_radius=25,fg_color="transparent",hover_color="purple",border_color="purple",border_width=2,command=lambda: but(5))
button5.grid(row=3,column=1,padx=5,pady=5)

button6=CTkButton(frame1,text="6",width=50,height=50,corner_radius=25,fg_color="transparent",hover_color="purple",border_color="purple",border_width=2,command=lambda: but(6))
button6.grid(row=3,column=2,padx=5,pady=5)

button1=CTkButton(frame1,text="1",width=50,height=50,corner_radius=25,fg_color="transparent",hover_color="purple",border_color="purple",border_width=2,command=lambda: but(1))
button1.grid(row=4,column=0,padx=5,pady=5)

button2=CTkButton(frame1,text="2",width=50,height=50,corner_radius=25,fg_color="transparent",hover_color="purple",border_color="purple",border_width=2,command=lambda: but(2))
button2.grid(row=4,column=1,padx=5,pady=5)

button3=CTkButton(frame1,text="3",width=50,height=50,corner_radius=25,fg_color="transparent",hover_color="purple",border_color="purple",border_width=2,command=lambda: but(3))
button3.grid(row=4,column=2,padx=5,pady=5)

button0=CTkButton(frame1,text="0",width=50,height=50,corner_radius=25,fg_color="transparent",hover_color="purple",border_color="purple",border_width=2,command=lambda: but(0))
button0.grid(row=5,column=1,padx=5,pady=5)

button_clear=CTkButton(frame1,text="Cls",width=47,height=47,corner_radius=23,fg_color="transparent",hover_color="purple",border_color="purple",border_width=2,command=clear)
button_clear.grid(row=5,column=0,padx=5,pady=5)


button_add=CTkButton(frame1,text="+",width=50,height=50,corner_radius=25,fg_color="transparent",hover_color="purple",border_color="purple",border_width=2,command=lambda: but("+"))
button_add.grid(row=2,column=3,padx=5,pady=5)

button_sub=CTkButton(frame1,text="-",width=50,height=50,corner_radius=25,fg_color="transparent",hover_color="purple",border_color="purple",border_width=2,command=lambda: but("-"))
button_sub.grid(row=3,column=3,padx=5,pady=5)

button_mul=CTkButton(frame1,text="x",width=50,height=50,corner_radius=25,fg_color="transparent",hover_color="purple",border_color="purple",border_width=2,command=lambda: but("*"))
button_mul.grid(row=4,column=3,padx=5,pady=5)

button_div=CTkButton(frame1,text="/",width=50,height=50,corner_radius=25,fg_color="transparent",hover_color="purple",border_color="purple",border_width=2,command=lambda: but("/"))
button_div.grid(row=5,column=2,padx=5,pady=5)

button_eql=CTkButton(frame1,text="=",width=50,height=50,corner_radius=25,fg_color="transparent",hover_color="purple",border_color="purple",border_width=2,command=equal)
button_eql.grid(row=5,column=3,padx=5,pady=5)


root.mainloop()