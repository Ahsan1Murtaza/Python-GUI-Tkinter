from tkinter import *
root=Tk()
root.geometry("500x400")
def myfunc():
    print("I am a function")

" to create a non drop down menu"
# menubar=Menu(root)
# menubar.add_command(label="File",command=myfunc)
# menubar.add_command(label="Edit",command=myfunc)
# root.config(menu=menubar)

" to create a drop down menu"
menubar=Menu(root)
file_menu=Menu(menubar)
file_menu.add_command(label="New project",command=myfunc)
file_menu.add_command(label="Save",command=myfunc)
file_menu.add_command(label="Save AS",command=myfunc)
file_menu.add_separator() # it adds a separator
file_menu.add_command(label="Print",command=myfunc)

menubar.add_cascade(label="File",menu=file_menu) # add_cscade (we are putting file_menu inside menubar with a label)

# Configure the root window to use the menubar
root.config(menu=menubar)


edit_menu=Menu(menubar,tearoff=0) 
edit_menu.add_command(label="Copy",command=myfunc)
edit_menu.add_command(label="Cut",command=myfunc)
edit_menu.add_command(label="Paste",command=myfunc)
edit_menu.add_separator() # it adds a separator
edit_menu.add_command(label="Print",command=myfunc)

menubar.add_cascade(label="Edit",menu=edit_menu) # add_cscade (we are putting file_menu inside menubar with a label)

# Configure the root window to use the menubar
root.config(menu=menubar)


root.mainloop()

# In Tkinter, if tearoff is set to 1 (the default), a dashed line appears at the top of the menu, and clicking on it will "tear off" the menu into a separate, floating window. By setting tearoff=0, you prevent this behavior, keeping the menu fixed in place