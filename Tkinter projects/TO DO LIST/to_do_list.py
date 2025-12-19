from tkinter import *
import tkinter.messagebox as tmsg
import random
import time

items=[] # storing items in a list

# BACKGROUND AND FOREGROUND COLORS WHEN ADDING ITEM IN A LIST
bg_colors = ["blue","red","purple","orange"] # bg colors for listbox
fg_colors = ["lightblue","pink","white","black"] # fg colors for listbox


# STORING COLORS TO USE IT AGAIN WHEN DELETING THE ROW
bg_colors_new=[]
fg_colors_new=[]

def add_item():

    item=(entry_widget_variable.get()).capitalize()
   
    if item:
        add_button.config(state=NORMAL)
        items.append(item)
     
       
        list_box.insert(END,f"{len(items)}. {item}")
        entry_widget.delete(0,END)

       
        bg_color=random.choice(bg_colors) # chosing random bg color from list
        fg_color=random.choice(fg_colors) # chosing random fg color from list

        bg_colors_new.append(bg_color) # storing bg color for again usage when deleteing
        fg_colors_new.append(fg_color) # storing fg color for again usage when deleteing
        
        list_box.itemconfig(END, {'bg': bg_color,"fg":fg_color})  # Change background color of the new item
       
    Checking()


        

def clear_items():
   
    item=entry_widget_variable.get()
    if items or item:
        list_box.delete(0,END)
        entry_widget.delete(0,END)
        items.clear() # emptying the list

        fg_colors_new.clear()
        bg_colors_new.clear()
        
    Checking()

def del_item():
    selected_item=list_box.curselection() # it will store selected item's index in a tuple so we can take that value by index 0
    if selected_item:

        del items[selected_item[0]]
        list_box.delete(0,END)

        del bg_colors_new[selected_item[0]]
        del fg_colors_new[selected_item[0]]

        for index,values in enumerate(items): # to insert values again after deleting selected value
            list_box.insert(END,f"{index+1}. {values}")
            list_box.itemconfig(END, {'bg': bg_colors_new[index],"fg":fg_colors_new[index]})  # Change background color of the new item
    check_delete_button()


# It check whether something is in entry widget or list
def Checking():
    # For checking clear_button
    item=entry_widget_variable.get()
    if item or items:
        clear_button.config(state=NORMAL)
        clear_button.config(bg="DarkOrange1",fg="red3")
    else:
        clear_button.config(state=DISABLED)
        clear_button.config(bg="white",fg="black")

    # For checking add_button
    if item:
        add_button.config(state=NORMAL)
        add_button.config(bg="green3",fg="dark green")
    else:
        add_button.config(state=DISABLED)
        add_button.config(bg="white",fg="black")

    check_delete_button()


# For checking delete button
def check_delete_button():
    if list_box.curselection() and list_box.focus_get() == list_box:
        delete_button.config(state=NORMAL)
        delete_button.config(bg="DarkOrange1",fg="red3")
    else:
        delete_button.config(state=DISABLED)
        delete_button.config(bg="white",fg="black")




root=Tk()
root.title("To Do App")

# main frame
frame=Frame(root,bg="black")
frame.pack(fill=BOTH,expand=TRUE)

# left side frame(inside frame)
frame1=Frame(frame,bg="gray25")
frame1.pack(fill=BOTH,expand=TRUE,side=LEFT)

# a frame which is inside left side frame frame1
frame1_1=Frame(frame1,bg="black")
frame1_1.grid(row=1,column=0)

# right side frame(inside frame)
frame2=Frame(frame,bg="white")
frame2.pack(fill=BOTH,expand=TRUE,side=RIGHT,padx=5)




# Heading label
label1=Label(frame1,text="TO DO LIST",font="Times 20 bold",pady=5,bg="DarkOrchid4",fg="white",padx=195)
label1.grid(row=0,column=1,columnspan=6)

# Text label
label2=Label(frame1_1,text="Write a task here ",font=10,fg="DarkOrange1")
label2.grid(row=0,column=0,padx=10)


# Image
# photo=PhotoImage(file="image.png")
# label=Label(frame1_1,image=photo,width=200)
# label.grid(row=4,column=0)


# SLIDING THE TEXT
text=""
txt="You can always change your plan, but only if you have one."
index=0
def sliding():
    global index,text
    if index>=len(txt):
        index=0
        text=""
        sliding()
    else:
        text+=txt[index]
        label3.config(text=text,font="Helvetica 12 bold")
        label3.after(100,sliding)
        index+=1

# Sliding text label
label3=Label(frame2,text=txt,font=10,fg="red",wraplength=300,height=3,anchor="n",width=30)
label3.grid(row=0,column=0,columnspan=2)



# Variables
entry_widget_variable=StringVar()
# Entry widget
entry_widget=Entry(frame1,width=50,font=15,textvariable=entry_widget_variable,fg="DarkOrchid4")
entry_widget.grid(row=1,column=1,sticky="news",pady=20)



# List box
list_box=Listbox(frame1,height=20,fg="DarkOrchid4",font=10)
list_box.grid(row=4,column=1,sticky="news")



# Add button
add_button=Button(frame2,text="Add Task",command=add_item,state=DISABLED,font="bold",width=10)
add_button.grid(row=1,column=0,sticky="n")

# Clear button
clear_button=Button(frame2,text="Clear Tasks",command=clear_items,state=DISABLED,font="bold",width=10)
clear_button.grid(row=1,column=1,sticky="n")

# Delete button
delete_button=Button(frame2,text="Delete Task",command=del_item,font="bold",width=10,state=DISABLED)
delete_button.grid(row=2,column=0,sticky="n")


# Bind the <KeyRelease> event to the checking function
entry_widget.bind("<KeyRelease>", lambda event: Checking())
sliding()



def on_focus_out():
    list_box.selection_clear(0, END)
    check_delete_button()

# Bind the <<ListboxSelect>> to the checking function
list_box.bind("<<ListboxSelect>>", lambda event: check_delete_button())
list_box.bind("<FocusOut>", lambda event: on_focus_out())
list_box.bind("<FocusIn>", lambda event: check_delete_button())


root.mainloop()