from tkinter import *
import tkinter.messagebox as tmsg
root=Tk()
root.geometry("500x400")
def myfunc():
    print("I am a function")


menubar=Menu(root)
file_menu=Menu(menubar)
file_menu.add_command(label="New project",command=myfunc)
file_menu.add_command(label="Save",command=myfunc)
file_menu.add_command(label="Save AS",command=myfunc)
file_menu.add_separator() # it adds a separator
file_menu.add_command(label="Print",command=myfunc)

menubar.add_cascade(label="File",menu=file_menu) 
root.config(menu=menubar)


edit_menu=Menu(menubar,tearoff=0) 
edit_menu.add_command(label="Copy",command=myfunc)
edit_menu.add_command(label="Cut",command=myfunc)
edit_menu.add_command(label="Paste",command=myfunc)
edit_menu.add_separator() # it adds a separator
edit_menu.add_command(label="Print",command=myfunc)

menubar.add_cascade(label="Edit",menu=edit_menu) 
root.config(menu=menubar)

def helpus():
    tmsg.showinfo("Help","Ahsan will help you with GUI") # its return value is ok

def rate():
    value=tmsg.askquestion("Question","Is our app good?") # its return value is yes or no
    if value == "yes":
        tmsg.showinfo("Rating","Plz give 5 star rating to us")
    else:
        tmsg.showinfo("","Tell us the problem, we will call you soon")

def func():
    ans=tmsg.askretrycancel("","Why you clicked fool") # its return value is true or false
    if ans:
        tmsg.showinfo("","Beta retry se kuch nahi hoga")
    else:
        tmsg.showinfo("","Bhut acha cancel kardia warna pithte")


help_menu=Menu(menubar,tearoff=0)
help_menu.add_command(label="Help",command=helpus)
help_menu.add_command(label="Rate us",command=rate)
help_menu.add_command(label="Dont click",command=func)

menubar.add_cascade(label="Help",menu=help_menu)
root.config(menu=menubar)




root.mainloop()
