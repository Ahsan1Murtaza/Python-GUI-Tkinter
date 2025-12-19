from tkinter import*
import tkinter.messagebox as tmsg
root=Tk()
root.geometry("500x400")

Label(root,text="Select the payment method",font="lucida 20 bold",fg="red").pack()
var=StringVar()
var.set("Radio") # setting any value that radio buttons dont have

radio=Radiobutton(root,text="Cash",variable=var,value="cash").pack(anchor="w")
radio=Radiobutton(root,text="Online",variable=var,value="online").pack(anchor="w")
radio=Radiobutton(root,text="Card",variable=var,value="card").pack(anchor="w")
"using different names will not affect the process"

def submit():
    tmsg.showinfo("Process done",f"Your payment method is {var.get()}")
Button(root,text="Submit",command=submit).pack()

root.mainloop()

# if we give any particular value which is in radio buttons value than that option will be selected as program starts