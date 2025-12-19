from docxtpl import DocxTemplate
from tkinter import *
from tkinter import ttk
import tkinter.messagebox as tmsg
import datetime
from tkinter.filedialog import asksaveasfilename
import os

# import sv_ttk # theme 


def clear_item():
    qty_spinbox.delete(0,END)
    qty_spinbox.insert(0,"1")
    desc_entry.delete(0,END)
    price_spinbox.delete(0,END)
    price_spinbox.insert(0,"0.0")


def new_invoice():
    f_name_entry.delete(0,END)
    l_name_entry.delete(0,END)
    phone_number_entry.delete(0,END)
    clear_item()

    tree.delete(*tree.get_children())

    invoice_list.clear()


invoice_list=[]
def add_item():
    qty=int(qty_spinbox.get())
    desc=desc_entry.get()
    price=float(price_spinbox.get())
    total=qty*price
    invoice_item=[qty,desc,price,total]
    tree.insert("",0,values=invoice_item)

    clear_item()
    invoice_list.append(invoice_item)




def generate_invoice():
    try:
        doc = DocxTemplate("invoice_template.docx")
        name = f_name_entry.get() + " " + l_name_entry.get()
        phone = phone_number_entry.get()

        subtotal = sum(item[3] for item in invoice_list)
        salestax = 0.1
        total = subtotal * (1 + salestax)


        # Render the template with context
        doc.render({
            "name": name,
            "phone": phone,
            "invoice_list": invoice_list,
            "subtotal": subtotal,
            "salestax": str(salestax * 100) + "%",
            "total": total
        })

        # Ask user where to save the file
        file_path = asksaveasfilename(
            defaultextension=".docx",
            filetypes=[("Word Document", "*.docx")],
            initialfile="invoice_" + name.replace(" ", "_") + "_" + datetime.datetime.now().strftime("%Y-%m-%d-%H%M%S"),
            title="Save Invoice As"
        )

        if file_path:
            # Save the document at the selected path
            doc.save(file_path)
            tmsg.showinfo("Invoice Complete", "Invoice saved successfully!")
        else:
            tmsg.showwarning("Save Cancelled", "Invoice save was cancelled.")
        
        # Clear for a new invoice
        new_invoice()

    except Exception as e:
        tmsg.showerror("Error", f"An error occurred: {e}")


                            

    

root=Tk()
root.title("Invoice Generator")

frame1=Frame(root)
frame1.pack(padx=20,pady=10)

f_name_label=Label(frame1,text="First Name")
f_name_label.grid(row=1,column=0)
f_name_entry=Entry(frame1)
f_name_entry.grid(row=2,column=0)

l_name_label=Label(frame1,text="Last Name")
l_name_label.grid(row=1,column=1)
l_name_entry=Entry(frame1)
l_name_entry.grid(row=2,column=1)

phone_number_label=Label(frame1,text="Phone Number")
phone_number_label.grid(row=1,column=2)
phone_number_entry=Entry(frame1)
phone_number_entry.grid(row=2,column=2)

qty_label=Label(frame1,text="Quantity")
qty_label.grid(row=3,column=0)
qty_spinbox=Spinbox(frame1,from_=1,to=100)
qty_spinbox.grid(row=4,column=0)

desc_label=Label(frame1,text="Description")
desc_label.grid(row=3,column=1)
desc_entry=Entry(frame1)
desc_entry.grid(row=4,column=1)

price_label=Label(frame1,text="Unit Price")
price_label.grid(row=3,column=2)
price_spinbox=Spinbox(frame1,from_=0.0,to=500,increment=0.5)
price_spinbox.grid(row=4,column=2)

add_item_button=Button(frame1,text="Add Item",command=add_item)
add_item_button.grid(row=5,column=2,pady=5)


scrollbar=Scrollbar(frame1,orient=VERTICAL)
scrollbar.grid(row=6,column=4,sticky="news")
scrollbar.config(bg="blue", troughcolor="lightgrey")

column=("qty","desc","price","total")
tree=ttk.Treeview(frame1,columns=column,show="headings",yscrollcommand=scrollbar.set)
tree.heading("qty",text="Quantity")
tree.heading("desc",text="Description")
tree.heading("price",text="Unit Price")
tree.heading("total",text="Total")

tree.grid(row=6,column=0,columnspan=3,padx=20)
scrollbar.config(command=tree.yview)



save_invoice_button=Button(frame1,text="Generate Invoice",command=generate_invoice)
save_invoice_button.grid(row=7,column=0,columnspan=3,sticky="news",padx=20,pady=5)

new_invoice_button=Button(frame1,text="New Invoice",command=new_invoice)
new_invoice_button.grid(row=8,column=0,columnspan=3,sticky="news",padx=20,pady=5)

# sv_ttk.set_theme("dark")

root.mainloop()