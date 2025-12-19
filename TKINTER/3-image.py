from tkinter import *
from PIL import Image , ImageTk # for other formats images
root=Tk()

root.geometry("300x300")

# photo=PhotoImage(file="q1.png")
# label=Label(image=photo).pack()

"FOR JPG IMAGES"
image=Image.open("download.jpg")
photo=ImageTk.PhotoImage(image)
label=Label(image=photo).pack()


root.mainloop()

# WE HAVE INSTALLED pip install pillow