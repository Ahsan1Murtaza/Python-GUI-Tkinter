from customtkinter import *
from PIL import Image

root=CTk()
# set_appearance_mode("light") # we can set light mode or dark mode

button=CTkButton(master=root,text="Click me",corner_radius=36,hover_color="red",fg_color="transparent",border_color="white",border_width=2)
button.place(relx=0.5,rely=0.5,anchor="center")

# image in a button
img=Image.open("image.png")
button=CTkButton(root,text="Click me",corner_radius=36,hover_color="red",fg_color="transparent",border_color="white",border_width=2,image=CTkImage(dark_image=img,light_image=img))
button.place(relx=0.5,rely=0.5,anchor="center")

root.mainloop()