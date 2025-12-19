from tkinter import*
root=Tk()
root.geometry("500x400")

l=Listbox(root)
l.pack()
# to insert an item in list box
l.insert(END,"First item of our list box") 

l.insert(ACTIVE,"Second item of our list box") # it will come first in listbox because of active
l.insert(ACTIVE,"Second items of our list box") 
i=1
def add():
    global i
    l.insert(ACTIVE,f"{i}")
    i+=1
Button(root,text="Add item",command=add).pack()

root.mainloop()

# END: Inserts items at the end of the list.
# ACTIVE: Inserts items at the beginning of the currently selected item/position (or at the start if nothing is selected).