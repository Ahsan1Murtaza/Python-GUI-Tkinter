from tkinter import *
root=Tk()
root.geometry("300x400")
def hello():
    print("The content is printed")
def name():
    print("The name is Ahsan")

frame=Frame(root,borderwidth=4)
frame.pack(side="left",anchor="nw")

button1=Button(frame,text="print",fg="red",width=10,height=5,command=hello) # in command we dont call the function but we simply write the name which tells to execute it
button1.pack(side="left")
button2=Button(frame,text="name",fg="red",width=10,height=5,command=name) # in command we dont call the function but we simply write the name which tells to execute it
button2.pack(side="left")


root.mainloop()
