from customtkinter import *

root=CTk()


text_box=CTkTextbox(root,border_color="red",border_width=2,scrollbar_button_color="pink",scrollbar_button_hover_color="red") # here scroll bar comes automatically
text_box.place(relx=0.5,rely=0.5,anchor="center")

root.mainloop()