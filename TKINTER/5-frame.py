from tkinter import *
root=Tk()

root.geometry("700x500")
f1=Frame(root,borderwidth=5,relief=SUNKEN)
f1.pack(side="left",fill="y")
f2=Frame(root,borderwidth=5,relief=SUNKEN,background="red")
f2.pack(side="top",fill="x")

label1=Label(f1,text="Project Tkinter",bg="grey")
label1.pack()
label2=Label(f2,text="This is sublime text",bg="black",fg="white",font="Helvetica 10 bold")
label2.pack()

root.mainloop()