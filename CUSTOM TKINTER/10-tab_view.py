from customtkinter import *

root=CTk()

tab_view=CTkTabview(root)
tab_view.pack()

tab_view.add("Tab 1")
tab_view.add("Tab 2")
tab_view.add("Tab 3")

label=CTkLabel(tab_view.tab("Tab 1"),text="This is tab1").pack()
label=CTkLabel(tab_view.tab("Tab 2"),text="This is tab2").pack()
label=CTkLabel(tab_view.tab("Tab 3"),text="This is tab3").pack()



root.mainloop()
