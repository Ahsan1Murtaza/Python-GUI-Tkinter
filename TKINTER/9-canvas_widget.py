from tkinter import *
root=Tk()

canvas_width=800
canvas_height=400
root.geometry(f"{canvas_width}x{canvas_height}")

can_widget=Canvas(root, width=canvas_width, height=canvas_height)
can_widget.pack()

# The line goes from x1,y1 to x2,y2
can_widget.create_line(0,0 , 800,400,fill="red")
can_widget.create_line(0,400 , 800,0,fill="blue")
can_widget.create_line(0,200 , 800,200,fill="green")

# To create a rectangle specify parameters as - coordinates of top left and coordinates of bottom right
can_widget.create_rectangle(350,50 , 450,70,fill="blue")

# creating text
can_widget.create_text(200,200,text="python")   # coordinates given is the centre of text

# creating oval
can_widget.create_oval(0,50 , 250,100,fill="blue")

root.mainloop()