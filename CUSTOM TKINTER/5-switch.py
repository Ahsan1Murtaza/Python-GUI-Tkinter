from customtkinter import *
from PIL import Image

root=CTk()


switch=CTkSwitch(root,text="Option",button_hover_color="orange")
switch.place(relx=0.5,rely=0.5,anchor="center")

root.mainloop()