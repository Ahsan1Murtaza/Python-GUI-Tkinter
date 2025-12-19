# status bar is not a widget we create a label and make it show like a status bar
from tkinter import *
root=Tk()
root.title("Status bar")
root.geometry("700x400")
def upload():
    sbar_variable.set("Busy")
    sbar.update()
    import time
    time.sleep(2)
    sbar_variable.set("Ready")

sbar_variable=StringVar()
sbar_variable.set("Ready")

sbar=Label(root,textvariable=sbar_variable)
sbar.pack(side=BOTTOM,anchor=W)


Button(root,text="Upload",command=upload,width=20).pack()

root.mainloop()