from tkinter import *
root=Tk()
root.geometry("500x400")

# changing background color
root.config(background="grey")

# changing the icon
root.wm_iconbitmap("twitter.ico")

# jis window mai GUI chal raha hai uski width and height 
width=root.winfo_screenwidth()
height=root.winfo_screenheight()
print(f"{width} {height}")

Button(root,text="CLOSE",command=root.destroy,width=10).pack()

root.mainloop()