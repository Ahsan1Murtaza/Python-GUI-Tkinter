from tkinter import *

root=Tk()
root.geometry("340x204")

# for storing values in file.txt
def getvals():
    with open("file.txt","a") as f:
        f.write(f"{name_value.get(), gmail_value.get(), gender_value.get(), phone_number_value.get(),terms_conditions_value.get()}\n")
    # Clear the input fields after writing to the file
    name_value.set("")
    gmail_value.set("")
    gender_value.set("")
    phone_number_value.set("")
    terms_conditions_value.set(0)
    


Label(root,text="AHSAN's TRAVEL AGENCY",font="comicsansms 14 bold",pady=10,bg="black",fg="white",padx=30).grid(row=0,column=0,columnspan=2)

# LABELS
name=Label(root,text="Name")
gmail=Label(root,text="Gmail")
gender=Label(root,text="Gender")
phone_number=Label(root,text="Phone number")
l1=Label(root,text="Do you agree our terms and condition").grid(row=5,column=1) # before checkbox asking


# variables
name_value=StringVar()
gmail_value=StringVar()
gender_value=StringVar()
phone_number_value=StringVar()
terms_conditions_value=IntVar()

# Checkbox
terms_conditions=Checkbutton(variable=terms_conditions_value).grid(row=5,column=2)

# button
Button(text="SUBMIT",command=getvals,pady=5).grid(row=5,column=0)

# Entries
name_entry=Entry(textvariable=name_value)
gmail_entry=Entry(textvariable=gmail_value)
gender_entry=Entry(textvariable=gender_value)
phone_number_entry=Entry(textvariable=phone_number_value)

# GRID
# grid labels
name.grid(row=1,column=0)
gmail.grid(row=2,column=0)
gender.grid(row=3,column=0)
phone_number.grid(row=4,column=0)

# grid entries
name_entry.grid(row=1,column=1)
gmail_entry.grid(row=2,column=1)
gender_entry.grid(row=3,column=1)
phone_number_entry.grid(row=4,column=1)



root.mainloop()