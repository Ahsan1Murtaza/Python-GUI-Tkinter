from customtkinter import *
from PIL import Image

root=CTk()


combo_box=CTkComboBox(master=root,values=["option1","option2","option3"],fg_color="blue",dropdown_fg_color="blue",dropdown_hover_color="purple",button_hover_color="red")
combo_box.place(relx=0.5,rely=0.5,anchor="center")

root.mainloop()