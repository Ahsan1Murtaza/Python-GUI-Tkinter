from tkinter import *

root=Tk()
root.geometry("500x300")
def func(event): # here parameter is required
    print(f"You clicked on the button {event.x}. at {event.y}")

widget=Button(root,text="Click me")
widget.pack()
widget1=Button(root,text="Click me")
widget1.pack()

widget.bind("<Button-1>",func)
widget1.bind("<Button-3>",func) # it will event only on right mouse click (the button can be pressed but event will only be done by right mouse click)
widget.bind("<Double-1>",quit) # it will close when double click


root.mainloop()

# Button-1: The left mouse button.
# Button-2: The middle mouse button (if available, typically the scroll wheel click).
# Button-3: The right mouse button.
# So, widget.bind("<Button-1>", func) binds the func function to the event where the user clicks the left mouse button on the widget.

'''the command=myfunc runs the function when the button is clicked.
The .bind("<Button-1>", event_func) runs the event_func when the left mouse button is clicked and provides additional information (event coordinates).'''