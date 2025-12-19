from tkinter import *
from tkinter import filedialog
import os



def save_file():
    file_path = filedialog.asksaveasfilename(defaultextension=".txt",filetypes=[("Text files","*.txt"),("All files","*.*")])
    if file_path:
        with open(file_path,"w") as f:
            f.write(text_widget.get("1.0","end"))
    root.title(os.path.basename(file_path)+"-Ahsan's Note Pad")

def open_file():
    file_path = filedialog.askopenfilename(defaultextension=".txt",filetypes=[("Text files","*.txt"),("All files","*.*")])
    if file_path:
        with open(file_path,"r") as f:
            text_widget.insert("1.0",f.read()) # .read() gets the content
    root.title(os.path.basename(file_path)+"-Ahsan's Note Pad")

def new_file():
    text_widget.delete(1.0,END)
    root.title("Untitled-Ahsan's Note Pad")

    


def cut():
    text_widget.event_generate("<<Cut>>")
def copy():
    text_widget.event_generate("<<Copy>>")

def paste():
    text_widget.event_generate("<<Paste>>")

def select_all():
    text_widget.tag_add("sel","1.0","end")




root=Tk()
root.title("Untitled-Ahsan's Note Pad")
root.geometry("620x420")
root.resizable(False,False)

# Text widget
text_widget=Text(root,font="Helvetica 10")
text_widget.pack(fill=BOTH,expand=True)

# Menu bar
menu_bar=Menu(root)

# File menu in menu bar
file_menu=Menu(menu_bar,tearoff=0)
file_menu.add_command(label="New",command=new_file) # 
file_menu.add_command(label="Open",command=open_file) # open
file_menu.add_command(label="Save",command=save_file) # save
file_menu.add_separator()
file_menu.add_command(label="Exit",command=root.quit) # exit
menu_bar.add_cascade(label="File",menu=file_menu) # adding file_menu to menu bar

# Edit menu
edit_menu=Menu(menu_bar,tearoff=0)
edit_menu.add_command(label="Cut",command=cut) # cut
edit_menu.add_command(label="Copy",command=copy) # copy
edit_menu.add_command(label="Paste",command=paste) # paste
edit_menu.add_command(label="Select ALl",command=select_all) # save all
menu_bar.add_cascade(label="Edit",menu=edit_menu) # adding edit_menu to menu bar

root.config(menu=menu_bar) # adding menu_bar to main window




root.mainloop()