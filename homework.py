from tkinter import *

def findProduct():
    num1 = int(entry1.get())
    num2 = int(entry2.get())
    product = num1 * num2
    resultLabel.config(text="Product= " + str(product))

window = Tk()
window.title("Product Calculator")
window.geometry("300x200")

Label(window, text="Enter first Nuumber").pack()
entry1 = Entry(window)
entry1.pack()

Label(window, text="Enter Second Number").pack()
entry2 = Entry(window)
entry2.pack()

Button(window, text="Find Product", command=findProduct).pack(pady=10)

resultLabel = Label(window, text="")
resultLabel.pack()

window.mainloop()