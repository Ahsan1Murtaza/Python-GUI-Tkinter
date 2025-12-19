from tkinter import *
root = Tk()
root.geometry("400x400")
root.title("TITLE")
title_label=Label(text="ksfjjefiejif eifj eif jei fj eif e fjei f  ie f ef e if e f ei fe i",bg="red",fg="white",padx=20,pady=20,borderwidth=10,relief="sunken")
title_label.pack(side="bottom",anchor="sw",fill="both")

root.mainloop()

# LABEL ATTRIBUTES
# text (adds the text)
# bg (background colour)
# fg (foreground colour)
# font (sets the font) There are two ways
# 1- font=("comicsansms",19,"bold")
# 2- font="comicsansms" 19 "bold"
# padx (x padding)
# pady (y padding)
# relief (border styling) ==> SUNKEN,RAISED,GROOVE,RIDGE


# PACK ATTRIBUTES
# anchor=nw (nw=northwest,sw,se,ne)
# side =top,bottom,right,left   ("bottom")
# fill  (fill="x" or X , fill="y" or Y or fill="both")
# padx 
# pady