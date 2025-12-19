from tkinter import *
import tkinter.messagebox as tmsg
root=Tk()
root.title("CALCULATOR -Ahsan")
root.geometry("392x380")

def but(val):
    current=e1.get()
    e1.delete(0,END)
    e1.insert(0,current+str(val))

def equal():
    result=eval(e1.get())
    e1.delete(0,END)
    e1.insert(0,result)

def clear():
    e1.delete(0,END)

e1=Entry(root,font="helvetica 30 bold")
e1.grid(row=0,column=0,columnspan=20)



b7 = Button(root, text="7",padx=40,pady=30,command=lambda : but(7))
b8 = Button(root, text="8",padx=40,pady=30,command=lambda : but(8))
b9 = Button(root, text="9",padx=40,pady=30,command=lambda : but(9))

b4 = Button(root, text="4",padx=40,pady=30,command=lambda : but(4))
b5 = Button(root, text="5",padx=40,pady=30,command=lambda : but(5))
b6 = Button(root, text="6",padx=40,pady=30,command=lambda : but(6))

b1 = Button(root, text="1",padx=40,pady=30,command=lambda : but(1))
b2 = Button(root, text="2",padx=40,pady=30,command=lambda : but(2))
b3 = Button(root, text="3",padx=40,pady=30,command=lambda : but(3))

b0 = Button(root, text="0",padx=40,pady=30,command=lambda : but(0))

badd=Button(root,text="+",padx=40,pady=30,command=lambda: but("+"))
bminus=Button(root,text="-",padx=41,pady=30,command=lambda: but("-"))
bmul=Button(root,text="*",padx=40,pady=30,command=lambda: but("*"))
bdiv=Button(root,text="/",padx=40,pady=30,command=lambda: but("/"))
bequal=Button(root,text="=",padx=40,pady=30,command=equal)
bclear=Button(root,text="CLS",padx=34,pady=30,command=clear)



def green():
    root.config(bg="green")
    e1.config(fg="lightgreen",bg="green")
    b1.config(bg="lightgreen",fg="green")
    b2.config(bg="lightgreen",fg="green")
    b3.config(bg="lightgreen",fg="green")
    b4.config(bg="lightgreen",fg="green")
    b5.config(bg="lightgreen",fg="green")
    b6.config(bg="lightgreen",fg="green")
    b7.config(bg="lightgreen",fg="green")
    b8.config(bg="lightgreen",fg="green")
    b9.config(bg="lightgreen",fg="green")
    b0.config(bg="lightgreen",fg="green")
    badd.config(bg="lightgreen",fg="green")
    bminus.config(bg="lightgreen",fg="green")
    bmul.config(bg="lightgreen",fg="green")
    bdiv.config(bg="lightgreen",fg="green")
    bequal.config(bg="lightgreen",fg="green")
    bclear.config(bg="lightgreen",fg="green")
    
def blue():
    root.config(bg="blue")
    e1.config(fg="lightgreen",bg="blue")
    b2.config(fg="blue",bg="lightblue")
    b1.config(fg="blue",bg="lightblue")
    b3.config(fg="blue",bg="lightblue")
    b4.config(fg="blue",bg="lightblue")
    b5.config(fg="blue",bg="lightblue")
    b6.config(fg="blue",bg="lightblue")
    b7.config(fg="blue",bg="lightblue")
    b8.config(fg="blue",bg="lightblue")
    b9.config(fg="blue",bg="lightblue")
    b0.config(fg="blue",bg="lightblue")
    badd.config(fg="blue",bg="lightblue")
    bminus.config(fg="blue",bg="lightblue")
    bmul.config(fg="blue",bg="lightblue")
    bdiv.config(fg="blue",bg="lightblue")
    bequal.config(fg="blue",bg="lightblue")
    bclear.config(fg="blue",bg="lightblue")
def red():
    root.config(bg="red")
    e1.config(fg="pink",bg="red")
    b2.config(fg="red",bg="pink")
    b1.config(fg="red",bg="pink")
    b3.config(fg="red",bg="pink")
    b4.config(fg="red",bg="pink")
    b5.config(fg="red",bg="pink")
    b6.config(fg="red",bg="pink")
    b7.config(fg="red",bg="pink")
    b8.config(fg="red",bg="pink")
    b9.config(fg="red",bg="pink")
    b0.config(fg="red",bg="pink")
    badd.config(fg="red",bg="pink")
    bminus.config(fg="red",bg="pink")
    bmul.config(fg="red",bg="pink")
    bdiv.config(fg="red",bg="pink")
    bequal.config(fg="red",bg="pink")
    bclear.config(fg="red",bg="pink")    
def none():
    root.config(bg="white")
    e1.config(fg="black",bg="white")
    b2.config(fg="black",bg="white")
    b1.config(fg="black",bg="white")
    b3.config(fg="black",bg="white")
    b4.config(fg="black",bg="white")
    b5.config(fg="black",bg="white")
    b6.config(fg="black",bg="white")
    b7.config(fg="black",bg="white")
    b8.config(fg="black",bg="white")
    b9.config(fg="black",bg="white")
    b0.config(fg="black",bg="white")
    badd.config(fg="black",bg="white")
    bminus.config(fg="black",bg="white")
    bmul.config(fg="black",bg="white")
    bdiv.config(fg="black",bg="white")
    bequal.config(fg="black",bg="white")
    bclear.config(fg="black",bg="white")

def help_():
    tmsg.showinfo("HELP","Ahsan will help you")

    
    

mainmenu=Menu(root)
colors=Menu(mainmenu,tearoff=0)
colors.add_command(label="None",command=none)
colors.add_command(label="green",command=green)
colors.add_command(label="blue",command=blue)
colors.add_command(label="red",command=red)
mainmenu.add_cascade(label="COLORS",menu=colors)
root.config(menu=mainmenu)

helps=Menu(mainmenu,tearoff=0)
helps.add_command(label="Help",command=help_)
mainmenu.add_cascade(label="Help",menu=helps)
root.config(menu=mainmenu)



b7.grid(row=1,column=0)
b8.grid(row=1,column=1)
b9.grid(row=1,column=2)

b4.grid(row=2,column=0)
b5.grid(row=2,column=1)
b6.grid(row=2,column=2)

b1.grid(row=3,column=0)
b2.grid(row=3,column=1)
b3.grid(row=3,column=2)

b0.grid(row=4,column=0)

bclear.grid(row=1,column=3)
badd.grid(row=2,column=3)
bminus.grid(row=3,column=3)
bmul.grid(row=4,column=1)
bdiv.grid(row=4,column=2)
bequal.grid(row=4,column=3)



root.mainloop()