from customtkinter import *

root=CTk()

# frame=CTkFrame(root)
# frame.place(relx=0.5,rely=0.5,anchor="center")


# We can also create scrollable frame and add multiple widgets to it
frame1=CTkScrollableFrame(root,fg_color="yellow")
frame1.pack(expand=TRUE)

button1=CTkButton(frame1,text="Click me",corner_radius=36,hover_color="red",fg_color="transparent",border_color="white",border_width=2)
button1.pack()
button2=CTkButton(frame1,text="Click me",corner_radius=36,hover_color="red",fg_color="transparent",border_color="white",border_width=2)
button2.pack()
button3=CTkButton(frame1,text="Click me",corner_radius=36,hover_color="red",fg_color="transparent",border_color="white",border_width=2)
button3.pack()

check_box=CTkCheckBox(master=frame1,checkbox_height=30,checkbox_width=30,text="Option",text_color="red",corner_radius=30,hover_color="purple")
check_box.pack()

check_box=CTkCheckBox(master=frame1,checkbox_height=30,checkbox_width=30,text="Option",text_color="red",corner_radius=30,hover_color="purple")
check_box.pack()




root.mainloop()