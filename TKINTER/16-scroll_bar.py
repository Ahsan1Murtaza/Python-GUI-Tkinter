from tkinter import *
root=Tk()
root.geometry("500x400")
root.title("Scroll bar")

# for connecting scroll bar to a widget
# 1. widget(yscrollcommand=scrollbar(which is a variable).set)
# 2. scrollbar.config(command=widget.yview)   

scrollbar=Scrollbar(root)
scrollbar.pack(side=RIGHT,fill=Y)

l1=Listbox(root,yscrollcommand=scrollbar.set)
for i in range(100):
    l1.insert(END,f"Item {i}")
l1.pack(fill=BOTH)
scrollbar.config(command=l1.yview)



root.mainloop()