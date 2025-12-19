from customtkinter import *
from PIL import Image

root=CTk()

entry=CTkEntry(root,text_color="purple",fg_color="transparent",font=("Times",20,"bold"),placeholder_text="write here...",placeholder_text_color="red")
entry.place(relx=0.5,rely=0.5,anchor="center")

root.mainloop()