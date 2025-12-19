from customtkinter import *
from PIL import Image

root=CTk()


check_box=CTkCheckBox(master=root,checkbox_height=30,checkbox_width=30,text="Option",text_color="red",corner_radius=30,hover_color="purple")
check_box.place(relx=0.5,rely=0.5,anchor="center")

root.mainloop()