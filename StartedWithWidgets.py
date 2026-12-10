from tkinter import *
from datetime import date

root = Tk()
root.title('Getting Started With Widgets')
root.geometry('400x300')

lbl = Label(text="Hey there!", fg="white", bg="red", height= 1, width= 300)



name_lbl = Label(text="Full Name", bg="red")
name_entry = Entry()



def display():
    name = name_entry.get()
    global Message
    message = "Welcome in Application \nTodays's date is: "
    greet = "Hello" + name + "\n"

    Text_box.insert(END, greet)
    Text_box.insert(END, message)
    Text_box.insert(END, date.today())

Text_box = Text(height=3)

btn = Button(text="Begin", command=display, height = 1, bg="green", fg="white")


lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
Text_box.pack()


root.mainloop()




