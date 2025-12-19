from tkinter import *
import tkinter.messagebox as tmsg

root=Tk()
root.geometry("500x400")

# vertical slider
slider1=Scale(root,from_=0,to=100)
slider1.pack(anchor="w")

Label(text="How many dollars you want?").pack()
# horizontal slider
slider2=Scale(root,from_=0, to=100,orient=HORIZONTAL)
slider2.pack()

def getdollar():
    tmsg.showinfo("",f"The {slider2.get()} dollars are credited in your account")

Button(root,text="CLick here",command=getdollar).pack()

slider3=Scale(root,from_=0,to=100,orient=HORIZONTAL,tickinterval=50,width=10)
slider3.set(50) # it will sets its default value to 50
slider3.pack()

root.mainloop()

# orient="horizontal" or orient=HORIZONTAL both are same but HORIZONTAL this is a good practise and make code readable