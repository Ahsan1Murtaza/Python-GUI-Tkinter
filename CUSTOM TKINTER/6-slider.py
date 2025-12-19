from customtkinter import *


root=CTk()


slider=CTkSlider(root,from_=0,to=100,number_of_steps=5,progress_color="pink",button_color="red",button_hover_color="orange")
slider.place(relx=0.5,rely=0.5,anchor="center")

root.mainloop()